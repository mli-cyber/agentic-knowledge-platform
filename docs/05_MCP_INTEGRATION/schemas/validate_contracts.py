"""Offline documentation-stage checks; requires Python jsonschema with Draft202012Validator.

Run from any directory: python validate_contracts.py
No network, no runtime or integration acceptance test. Only local schema refs allowed.
"""
from pathlib import Path
import json
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent
FILES = ("tool_contracts.schema.json", "integration_records.schema.json")
schemas = {name: json.loads((ROOT / name).read_text()) for name in FILES}

def reject_external_refs(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in ("$ref", "$dynamicRef") and not value.startswith("#/"):
                raise ValueError(f"Nonlocal reference: {value}")
            reject_external_refs(value)
    elif isinstance(node, list):
        for value in node:
            reject_external_refs(value)

for schema in schemas.values():
    reject_external_refs(schema)
    Draft202012Validator.check_schema(schema)

cases = json.loads((ROOT / "schema_fixtures.json").read_text())["cases"]
failures = []
for case in cases:
    root = schemas[case["file"]]
    # Re-root the selected definition without copying or losing local references.
    selected = {"$schema": root["$schema"], "$defs": root["$defs"],
                "$ref": "#/$defs/" + case["pointer"]}
    validator = Draft202012Validator(selected, format_checker=FormatChecker())
    actual = validator.is_valid(case["instance"])
    if actual != case["valid"]:
        failures.append(case["name"])
        print("MISMATCH:", case["name"], actual, "expected", case["valid"])
print(f"{len(cases)-len(failures)}/{len(cases)} schema fixture expectations matched")
raise SystemExit(bool(failures))
