"""Build a teaching workbook from actual combined evidence and the requirement register."""
import csv,json,sys
from pathlib import Path
from collections import Counter
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
from openpyxl.chart import PieChart,Reference
source=Path(sys.argv[1])
rows=json.loads(source.read_text(encoding="utf-8"))
wb=Workbook()
summary=wb.active
summary.title="Summary"
summary.append(["Status","Count"])
counts=Counter(r["Status"] for r in rows)
for status in sorted(set(counts)|{"PASS","FAIL","SKIPPED","ERROR"}):
    summary.append([status,counts[status]])
chart=PieChart()
chart.title="Recorded test outcomes"
chart.add_data(Reference(summary,min_col=2,min_row=1,max_row=summary.max_row),titles_from_data=True)
chart.set_categories(Reference(summary,min_col=1,min_row=2,max_row=summary.max_row))
summary.add_chart(chart,"D2")
fields=["Framework","Test title","Status","Duration","Expected result","Actual result summary","Evidence"]
for name,subset in [("All results",rows)]+[(f,[r for r in rows if r["Framework"]==f]) for f in ("pytest","MSTest","Playwright")]:
    ws=wb.create_sheet(name);ws.append(fields)
    for row in subset:ws.append([row.get(k) for k in fields])
with open("client_requirements/traceability.csv",encoding="utf-8-sig") as f:
    ws=wb.create_sheet("Baseline traceability")
    for row in csv.reader(f):ws.append(row)
templates={
"Master test plan":["Test ID","Requirement ID","Title","Method","Priority","Preconditions","Steps","Test data","Expected result","Actual result","Status","Version","Evidence"],
"Defect register":["Defect ID","Test ID","Description","Reproduction steps","Expected","Actual","Severity","Affected version","Fix version","Status"],
"Regression history":["Run ID","Commit","Test ID","Previous status","Current status","Evidence"],
"Acceptance testing":["Requirement ID","Tester","Steps","Expected","Actual","Status","Comments"],
"Usability testing":["Task","Participant alias","Observation","Duration","Outcome","Recommendation"],
"Performance and stress":["Scenario","Users","Duration","Response time","Failure rate","Threshold","Evidence"],
"Security testing":["Tool","Finding","Severity","Evidence","Recommendation"],
"Recommendations":["Evidence reference","Finding","Proposed improvement","Justification","Priority"]}
for name,headers in templates.items():
    ws=wb.create_sheet(name);ws.append(headers)
    ws.append(["Student input required — no executed evidence imported"])
for ws in wb:
    ws.freeze_panes="A2"
    ws.auto_filter.ref=ws.dimensions
    for cell in ws[1]:
        cell.font=Font(bold=True,color="FFFFFF")
        cell.fill=PatternFill("solid",fgColor="24476A")
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width=min(70,max(18,max(len(str(c.value or "")) for c in col)+2))
        for c in col:
            if c.data_type=="f":c.data_type="s"
wb.save(source.parent/"Unit13_Master_Test_Evidence.xlsx")
