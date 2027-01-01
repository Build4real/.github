"""Local structural checks. Run python scripts/validate.py (requires PyYAML)."""
from pathlib import Path
import json
import re
import yaml

root = Path(__file__).resolve().parent.parent
forms = list((root / ".github/ISSUE_TEMPLATE").glob("[0-9]*.yml"))
assert len(forms) == 4
for path in forms:
    form = yaml.safe_load(path.read_text())
    assert form["name"] and form["description"] and form["title"]
    ids = []
    for field in form["body"]:
        assert field["type"] in {"markdown", "input", "textarea", "dropdown", "checkboxes"}
        assert isinstance(field["attributes"], dict)
        if field["type"] != "markdown":
            ids.append(field["id"])
            assert re.fullmatch(r"[a-zA-Z0-9_-]+", field["id"])
            assert field["attributes"]["label"]
        if field["type"] == "checkboxes":
            assert any(option.get("required") for option in field["attributes"]["options"])
    assert any("PUBLIC" in field["attributes"].get("value", "") for field in form["body"])
    assert any(option.get("required") and "18 or older" in option["label"] for field in form["body"] if field["type"] == "checkboxes" for option in field["attributes"]["options"])
    assert len(ids) == len(set(ids))
    print(f"OK form {path.name}: {len(ids)} fields")
config = yaml.safe_load((root / ".github/ISSUE_TEMPLATE/config.yml").read_text())
assert config["blank_issues_enabled"] is False and len(config["contact_links"]) == 3
workflow = yaml.safe_load((root / "workflow-templates/python-ci.yml").read_text())
events = workflow.get("on", workflow.get(True))
assert set(events) == {"push", "pull_request"}
assert workflow["permissions"] == {"contents": "read"}
assert not any("secrets." in str(step) for step in workflow["jobs"]["unit-tests"]["steps"])
action = workflow["jobs"]["unit-tests"]["steps"][0]
assert re.fullmatch(r"actions/checkout@[a-f0-9]{40}", action["uses"])
assert action["with"]["persist-credentials"] is False
job = workflow["jobs"]["unit-tests"]
assert job["strategy"]["matrix"]["python"] == ["3.12", "3.15"]
assert re.fullmatch(r"actions/setup-python@[a-f0-9]{40}", job["steps"][1]["uses"])
assert job["steps"][1]["with"]["python-version"] == "${{ matrix.python }}"
props = json.loads((root / "workflow-templates/python-ci.properties.json").read_text())
assert props["categories"] == ["Python"]
print("OK config and CI template structure")
count = 0
for md in root.rglob("*.md"):
    for match in re.findall(r"\]\(([^)]+)\)", md.read_text()):
        if not match.startswith(("https://", "http://", "#")):
            assert (md.parent / match.split("#")[0]).exists(), (md, match)
            count += 1
print(f"OK {count} relative Markdown links")
