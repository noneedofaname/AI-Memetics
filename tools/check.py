"""Offline checks for the Genesis research kit. Run with Python 3.10+."""
import json
import re
from copy import deepcopy
from pathlib import Path
from xml.etree import ElementTree

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
E = ROOT / "experiments/E001-semantic-specimen"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check_docs():
    docs = list(ROOT.rglob("*.md"))
    links = 0
    for path in docs:
        for target in re.findall(r"\]\(([^)]+)\)", read(path)):
            if target.startswith("https://"):
                continue
            p = (path.parent / target.split("#")[0]).resolve()
            assert p.is_relative_to(ROOT) and p.exists(), (path, target)
            links += 1
    templates = list((ROOT / ".github/ISSUE_TEMPLATE").glob("*.md"))
    assert len(templates) >= 7
    for t in templates:
        meta = yaml.safe_load(read(t).split("---", 2)[1])
        assert meta["name"] and meta["about"] and meta["title"]
    citation = yaml.safe_load(read("CITATION.cff"))
    assert citation["version"] == "0.1.0" and citation["authors"]
    assert set(citation["license"]) == {"CC-BY-4.0", "MIT"}
    assert all(x in read("LICENSE") for x in ["MIT License", "CC BY 4.0"])
    keys = re.findall(r"^@\w+\{([^,]+),", read("docs/REFERENCES.bib"), re.M)
    assert len(keys) == len(set(keys)) >= 9
    assert all(f"`{k}`" in read("docs/LITERATURE.md") for k in keys)
    ElementTree.parse(ROOT / "assets/lineages.svg")
    print(f"{len(docs)} documents, {links} local links, {len(templates)} templates, "
          f"{len(keys)} citation keys, metadata and SVG OK")


def check_registry():
    schema = json.loads(read("registry/schema.json"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    records = list((ROOT / "registry").glob("*.json"))
    ids = set()
    for path in records:
        if path.name == "schema.json":
            continue
        record = json.loads(read(path))
        validator.validate(record)
        assert record["id"] not in ids
        ids.add(record["id"])
    base = json.loads(read("registry/fictional.example.json"))
    for updates in ({"id": "AM-000001"}, {"date": "2026-02-30"},
                    {"safety_review": "approved"}, {"fictional": False}):
        assert not validator.is_valid({**base, **updates})
    for updates in ({"blocks": 1}, {"observation": "unearned"}, {"grade": "E4"}):
        invalid = deepcopy(base)
        invalid["claims"][0].update(updates)
        assert not validator.is_valid(invalid)
    print(f"Schema, {len(ids)} record(s) and 7 rejection cases OK")


def check_cards():
    panels = []
    for name in ["PROMPT.md", "PROMPT.zh-CN.md"]:
        blocks = re.findall(r"```text\n(.*?)\n```", read(E / name), re.S)
        assert len(blocks) == 3
        for block, border in zip(blocks, ["dashed", "dashed", "solid"]):
            for zh, en in [("虚线", "dashed"), ("实线", "solid"),
                           ("黄", "yellow"), ("蓝", "blue")]:
                block = block.replace(zh, en)
            assert border in block.splitlines()[1]
            rows = [s.split(" | ") for s in block.splitlines() if " | " in s]
            assert [r[0] for r in rows] == list("12345678")
            panels.append(rows)
            key = "".join("Y" if n == "2" and b == border else "N"
                          for _, n, b, _ in rows)
            expected = "YNNNNYNN" if border == "dashed" else "NNYNYNNN"
            assert key == expected and key in read(E / "PROTOCOL.md")
    assert all(panel == panels[0] for panel in panels)
    print("Six bilingual prompt cards and derived answer keys OK")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run checks without Python optimization.")
    check_docs()
    check_registry()
    check_cards()
