import sys,json,csv
from pathlib import Path
import xml.etree.ElementTree as ET
from openpyxl import Workbook
from openpyxl.styles import Font
rows=[]
for path in Path(sys.argv[1]).rglob("*"):
    if path.suffix not in (".xml",".trx"): continue
    root=ET.parse(path).getroot()
    if path.suffix==".trx":
        for c in root.findall(".//{*}UnitTestResult"):
            outcome=c.get("outcome","Unknown")
            rows.append(["MSTest",c.get("testName"),{"Passed":"PASS","Failed":"FAIL","NotExecuted":"SKIPPED"}.get(outcome,outcome),c.get("duration"),"See test specification",outcome,str(path)])
    else:
        for c in root.iter("testcase"):
            status="ERROR" if c.find("error") is not None else "FAIL" if c.find("failure") is not None else "SKIPPED" if c.find("skipped") is not None else "PASS"
            rows.append(["Playwright" if "playwright" in str(path).lower() else "pytest",c.get("name"),status,c.get("time"),"See test specification","Assertions passed" if status=="PASS" else status,str(path)])
if not rows: raise SystemExit("No test evidence found")
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
headers=["Framework","Test title","Status","Duration","Expected result","Actual result summary","Evidence"]
with (out/"combined.csv").open("w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f);w.writerow(headers);w.writerows(rows)
(out/"combined.json").write_text(json.dumps([dict(zip(headers,r)) for r in rows],indent=2),encoding="utf-8")
wb=Workbook();ws=wb.active;ws.title="Combined evidence";ws.append(headers)
for row in rows:
    ws.append(row)
    for c in ws[ws.max_row]:
        if c.data_type=="f":c.data_type="s"
for c in ws[1]:c.font=Font(bold=True)
ws.freeze_panes="A2";ws.auto_filter.ref=ws.dimensions
for col,width in zip("ABCDEFG",[18,65,15,22,35,35,65]):ws.column_dimensions[col].width=width
wb.save(out/"combined.xlsx")
