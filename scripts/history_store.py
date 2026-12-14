"""Import actual combined reports into a persistent local SQLite database."""
import sqlite3,json,sys
from pathlib import Path
db,run,commit,report=sys.argv[1:5]
rows=json.loads(Path(report).read_text(encoding="utf-8"))
with sqlite3.connect(db) as con:
 con.execute("CREATE TABLE IF NOT EXISTS runs(run_id TEXT PRIMARY KEY, commit_sha TEXT, imported_at TEXT DEFAULT CURRENT_TIMESTAMP, evidence TEXT NOT NULL)")
 con.execute("INSERT INTO runs(run_id,commit_sha,evidence) VALUES(?,?,?) ON CONFLICT(run_id) DO UPDATE SET commit_sha=excluded.commit_sha,evidence=excluded.evidence",(run,commit,json.dumps(rows)))
 print(json.dumps([{"run_id":r[0],"commit":r[1],"imported_at":r[2],"counts":{s:sum(x.get("Status")==s for x in json.loads(r[3])) for s in ("PASS","FAIL","SKIPPED","ERROR")}} for r in con.execute("SELECT * FROM runs ORDER BY imported_at")],indent=2))
