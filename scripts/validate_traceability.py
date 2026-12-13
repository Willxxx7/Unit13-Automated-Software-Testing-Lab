import ast
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
MATRIX = ROOT / "client_requirements" / "traceability.json"
TEST_FILE = ROOT / "tests" / "test_retail.py"


def marker_values(call_node):
    values = []
    for arg in call_node.args:
        if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
            values.append(arg.value)
    return values


def get_test_markers():
    tree = ast.parse(TEST_FILE.read_text(encoding="utf-8"), filename=str(TEST_FILE))
    test_ids = set()
    requirements = set()
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if not node.name.startswith("test_"):
            continue
        for decorator in node.decorator_list:
            if not isinstance(decorator, ast.Call):
                continue
            attribute = decorator.func
            if not isinstance(attribute, ast.Attribute) or not isinstance(attribute.value, ast.Attribute):
                continue
            if attribute.value.attr == "mark":
                if attribute.attr == "test_id":
                    test_ids.update(marker_values(decorator))
                elif attribute.attr == "requirement":
                    requirements.update(marker_values(decorator))
    return test_ids, requirements


def main():
    matrix = json.loads(MATRIX.read_text(encoding="utf-8"))
    requirement_rows = matrix["requirements"]
    requirement_ids = {row["requirement_id"] for row in requirement_rows}
    expected_requirements = {f"REQ-{number:03d}" for number in range(1, 11)}
    if requirement_ids != expected_requirements:
        raise SystemExit(f"Requirement matrix mismatch: {sorted(requirement_ids)}")

    source_test_ids, source_requirements = get_test_markers()
    matrix_test_ids = {
        test_id
        for row in requirement_rows
        for test_id in row["test_ids"]
    }
    matrix_requirements = requirement_ids

    missing_test_ids = source_test_ids - matrix_test_ids
    extra_test_ids = matrix_test_ids - source_test_ids
    missing_requirements = source_requirements - matrix_requirements

    if missing_test_ids or extra_test_ids or missing_requirements:
        raise SystemExit(
            "Traceability mismatch: "
            f"missing_test_ids={sorted(missing_test_ids)}, "
            f"extra_test_ids={sorted(extra_test_ids)}, "
            f"missing_requirements={sorted(missing_requirements)}"
        )

    print("Traceability validation passed")
    print(f"Requirements: {len(requirement_ids)}")
    print(f"Automated test IDs: {len(source_test_ids)}")


if __name__ == "__main__":
    main()
