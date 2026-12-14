"""Convert pytest JUnit evidence to CSV, JSON and Excel. No invented results."""
import csv
import json
import sys
from pathlib import Path
import xml.etree.ElementTree as ET
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

def generate(source, destination):
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)
    rows = []
    for case in ET.parse(source).getroot().iter("testcase"):
        failure = case.find("failure")
        error = case.find("error")
        skipped = case.find("skipped")
        detail = next((x for x in (failure, error, skipped) if x is not None), None)
        status = "ERROR" if error is not None else "FAIL" if failure is not None else "SKIPPED" if skipped is not None else "PASS"
        rows.append({"Test title": case.get("name"), "Class": case.get("classname"), "Status": status,
                     "Duration seconds": case.get("time"), "Expected result": "Requires test specification",
                     "Actual result": (detail.get("message") or detail.text or status) if detail is not None else "Assertions passed; observed values not captured",
                     "Evidence": str(source)})
    fields = ["Test title","Class","Status","Duration seconds","Expected result","Actual result","Evidence"]
    with (destination / "results.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    (destination / "results.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    book = Workbook()
    sheet = book.active
    sheet.title = "Test results"
    sheet.append(fields)
    for row in rows:
        sheet.append([row[k] for k in fields])
        for cell in sheet[sheet.max_row]:
            if cell.data_type == "f":
                cell.data_type = "s"
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="24476A")
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    for col, width in zip("ABCDEFG", [55,40,15,20,40,75,45]):
        sheet.column_dimensions[col].width = width
    book.save(destination / "results.xlsx")
    return rows

if __name__ == "__main__":
    generate(sys.argv[1], sys.argv[2])
