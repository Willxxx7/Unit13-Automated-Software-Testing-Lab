"""Run a controlled mutation in a temporary copy, never modify the working application."""
import shutil,tempfile,subprocess,sys,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/"regression-evidence"
out.mkdir(exist_ok=True)
results=[]
for label,old,new in [("baseline",None,None),("discount-100-boundary","subtotal_pence >= 10000","subtotal_pence > 10000"),("discount-250-boundary","subtotal_pence >= 25000","subtotal_pence > 25000")]:
    with tempfile.TemporaryDirectory() as tmp:
        dest=Path(tmp)/"lab"
        shutil.copytree(root,dest,ignore=shutil.ignore_patterns(".git",".venv","venv","node_modules","__pycache__","regression-evidence","htmlcov","test-results","combined-evidence"))
        path=dest/"app/main.py"
        if old:
            code=path.read_text(encoding="utf-8")
            if code.count(old)!=1:raise RuntimeError("Mutation target changed: "+old)
            path.write_text(code.replace(old,new),encoding="utf-8")
        run=subprocess.run([sys.executable,"-m","pytest","-q","--junitxml="+str(out/(label+".xml"))],cwd=dest,capture_output=True,text=True)
        (out/(label+".log")).write_text(run.stdout+run.stderr,encoding="utf-8")
        results.append({"scenario":label,"exit_code":run.returncode,"outcome":("BASELINE PASS" if run.returncode==0 else "BASELINE FAILED") if not old else ("SURVIVED" if run.returncode==0 else "KILLED" if run.returncode==1 else "INCONCLUSIVE")})
(out/"history.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
if results[0]["exit_code"]!=0 or any(r["outcome"]=="INCONCLUSIVE" for r in results):sys.exit(1)
