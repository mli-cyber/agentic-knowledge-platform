"""Offline documentation-stage checks; requires Python jsonschema Draft202012Validator.
Run from any directory. Only local JSON-pointer references; no network retrieval.
No runtime, integration, semantic, authorization, or operational acceptance claim.
"""
from pathlib import Path
import json
import re
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry
from referencing.exceptions import NoSuchResource
from review_schema_cases import build_review_cases

ROOT = Path(__file__).resolve().parent
MAX_JSON_BYTES = 5_000_000
MAX_DEPTH = 80

def unique_members(pairs):
    obj = {}
    for k,v in pairs:
        if k in obj:
            raise ValueError("Duplicate JSON member: " + k)
        obj[k] = v
    return obj

def reject_constant(value):
    raise ValueError("Invalid nonfinite JSON number: " + value)

def strict_json(path):
    if path.stat().st_size > MAX_JSON_BYTES:
        raise ValueError("Oversized JSON fixture: " + path.name)
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_members,
                      parse_constant=reject_constant)
    def check_depth(value, depth=0):
        if depth > MAX_DEPTH:
            raise ValueError("Excessive fixture/schema nesting")
        if isinstance(value, dict):
            for v in value.values():
                check_depth(v,depth+1)
        elif isinstance(value, list):
            for v in value:
                check_depth(v,depth+1)
    check_depth(data)
    return data

FILES = ("tool_contracts.schema.json", "integration_records.schema.json")
DIALECT = "https://json-schema.org/draft/2020-12/schema"


def deny_retrieval(uri):
    raise NoSuchResource(ref=uri)


LOCAL_REGISTRY = Registry(retrieve=deny_retrieval)


def resolve_pointer(root, ref):
    if not isinstance(ref, str) or not ref.startswith("#/$defs/") or "%" in ref:
        raise ValueError(f"Unsupported/nonlocal reference: {ref!r}")
    node = root
    for part in ref[2:].split("/"):
        if "~" in part and __import__("re").search(r"~(?![01])", part):
            raise ValueError(f"Invalid JSON pointer escape: {ref}")
        key = part.replace("~1", "/").replace("~0", "~")
        try:
            if isinstance(node, dict):
                node = node[key]
            elif isinstance(node,list):
                if not re.fullmatch(r"(0|[1-9][0-9]*)",key):
                    raise ValueError("Invalid canonical pointer index")
                node = node[int(key)]
            else:
                raise ValueError("Pointer traverses scalar")
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise ValueError(f"Unresolved reference: {ref}") from exc
    if not isinstance(node, (dict, bool)):
        raise ValueError(f"Reference does not resolve to a schema: {ref}")
    return node


def check_local_schema(root):
    if root.get("$schema") != DIALECT:
        raise ValueError("Unexpected schema dialect")

    def walk(node):
        if isinstance(node, dict):
            for key, value in node.items():
                if key in ("$id", "$anchor", "$dynamicAnchor", "$dynamicRef", "$recursiveRef", "$recursiveAnchor"):
                    raise ValueError(f"Unsupported schema scope/indirection keyword: {key}")
                if key == "$ref":
                    resolve_pointer(root, value)
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
    walk(root)
    Draft202012Validator.check_schema(root)


def validator(schema):
    return Draft202012Validator(schema, format_checker=FormatChecker(), registry=LOCAL_REGISTRY)


def local_reference_guards():
    probes = [
        {"$ref": "https://example.invalid/schema"},
        {"$ref": "#/$defs/missing"},
        {"$id": "https://example.invalid/rebased"},
        {"$dynamicRef": "#/$defs/local"},
        {"$ref": "#/$defs/items/-1"},
        {"$ref": "#/$defs/items/01"},
    ]
    for probe in probes:
        try:
            check_local_schema({"$schema": DIALECT, "$defs": {"local": {"type": "string"}, "items":[{"type":"string"},{"type":"number"}]}, **probe})
        except ValueError:
            continue
        raise AssertionError(f"Local-reference guard failed: {probe}")
    return len(probes)


def main():
    schemas = {name: strict_json(ROOT / name) for name in FILES}
    for schema in schemas.values():
        check_local_schema(schema)
    guard_count = local_reference_guards()
    original = strict_json(ROOT / "schema_fixtures.json")["cases"]
    review = build_review_cases(original)
    cases = original + review
    names = set()
    coverage = {}
    failures = []
    root_checks = 0
    for case in cases:
        if set(case) != {"name", "file", "pointer", "valid", "instance"}:
            raise ValueError("Fixture metadata not allowed: "+str(case.get("name")))
        name = case["name"]
        if name in names or not isinstance(name, str) or not name.strip() or not isinstance(case["valid"], bool) or case["file"] not in FILES or not isinstance(case["pointer"],str):
            raise ValueError(f"Invalid/duplicate fixture metadata: {name}")
        names.add(name)
        root = schemas[case["file"]]
        pointer = case["pointer"]
        if pointer not in root["$defs"]:
            raise ValueError(f"Unknown fixture definition: {pointer}")
        selected = {"$schema": DIALECT, "$defs": root["$defs"], "$ref": "#/$defs/" + pointer}
        actual = validator(selected).is_valid(case["instance"])
        expected = case["valid"]
        coverage.setdefault((case["file"], pointer), set()).add(expected)
        if actual != expected:
            failures.append(name)
            print("MISMATCH:", name, actual, "expected", expected)
        if any(branch.get("$ref") == selected["$ref"] for branch in root["oneOf"]):
            root_checks += 1
            if validator(root).is_valid(case["instance"]) != expected:
                failures.append(name + " (root union)")
                print("ROOT UNION MISMATCH:", name)
    required = {(FILES[0], n) for n in schemas[FILES[0]]["$defs"] if n.endswith(("_input", "_result"))}
    required |= {(FILES[1], b["$ref"].split("/")[-1]) for b in schemas[FILES[1]]["oneOf"]}
    missing = [f"{file}:{pointer}" for file, pointer in sorted(required) if coverage.get((file, pointer)) != {True, False}]
    if missing:
        print("MISSING POSITIVE/NEGATIVE COVERAGE:", ", ".join(missing))
    selected_failures=sum(not n.endswith(" (root union)") for n in failures)
    print(f"{len(cases)-selected_failures}/{len(cases)} schema fixture expectations matched ({len(original)} original + {len(review)} additive review/Phase 3)")
    print(f"{len(required)-len(missing)}/{len(required)} input/result/record definitions have positive and negative cases; {root_checks} root-union checks; {guard_count} local-reference guard probes")
    return int(bool(failures or missing))


if __name__ == "__main__":
    raise SystemExit(main())
