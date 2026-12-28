"""Workbench-owned static inspection only. Never import or execute target sources."""
from pathlib import Path
import ast
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
errors = []
def check(ok, message):
    if not ok:
        errors.append(message)

skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
check(len(skills) == 12, "Expected exactly 12 skills")
for file in skills:
    text = file.read_text(encoding="utf-8")
    check(text.startswith("---\n"), f"Frontmatter missing: {file.relative_to(ROOT)}")
    match = re.search(r"^name: ([a-z0-9-]+)$", text, re.M)
    check(bool(match) and match.group(1) == file.parent.name, f"Skill name: {file.parent.name}")
    check(bool(re.search(r'^description: "[^\n]+"$', text, re.M)), f"Description: {file.parent.name}")

python_files = sorted((ROOT / "integrations").rglob("*.py")) + [Path(__file__)]
for file in python_files:
    try:
        ast.parse(file.read_text(encoding="utf-8"), filename=str(file))
    except SyntaxError:
        errors.append(f"Python syntax: {file.relative_to(ROOT)}")

for name in ("apify", "publora", "pixfaro"):
    file = ROOT / "integrations/lib" / (name + "_client.py")
    text = file.read_text(encoding="utf-8")
    check(f'GuardedSession("{name}")' in text, f"Missing transport gate: {name}")
    check("requests.Session()" not in text, f"Unguarded Session: {name}")
    tree = ast.parse(text)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            base = node.func.value
            check(not (isinstance(base, ast.Name) and base.id == "requests" and node.func.attr in {"get", "post", "put", "delete", "request"}), f"Direct requests bypass: {name}")
backend = ast.parse((ROOT / "integrations/lib/backend_selector.py").read_text(encoding="utf-8"))
for node in ast.walk(backend):
    if isinstance(node, ast.If) and ast.unparse(node.test) == "backend == 'diy'":
        check(isinstance(node.body[0], ast.Raise), "Custom poster branch lacks refusal")
guard = (ROOT / "integrations/guard.py").read_text(encoding="utf-8")
for required in ("enable_external=False", "_ACTIVE.reset(token)", 'state["next"] += 1', 'user_reply != "APPROVE "', 'remaining <= 600'):
    check(required in guard, "Missing structural guard feature: " + required)

# Host adapter checks inspect source; no callback or subprocess is executed.
host_source = (ROOT / "integrations/host_adapters.py").read_text(encoding="utf-8")
host_tree = ast.parse(host_source)
for function_name, sink_name in (("execute_mcp", "call_tool"), ("run_custom_poster", "subprocess.run")):
    function = next(n for n in host_tree.body if isinstance(n, ast.FunctionDef) and n.name == function_name)
    calls = [n for n in ast.walk(function) if isinstance(n, ast.Call)]
    claims = [n.lineno for n in calls if ast.unparse(n.func) == "_claim"]
    sinks = [n.lineno for n in calls if ast.unparse(n.func) == sink_name]
    check(bool(claims) and bool(sinks) and min(claims) < min(sinks), "Host gate does not precede sink: " + function_name)
    check(any(a.arg == "enable_external" and isinstance(v, ast.Constant) and v.value is False
              for a, v in zip(function.args.kwonlyargs, function.args.kw_defaults)), "Host action enabled by default")
check("shell=False" in host_source and "env=dict(runtime_env or {})" in host_source, "Poster shell/environment control missing")
check("_USED.add(digest)" in host_source, "Host approval replay control absent")

md_files = [f for f in ROOT.rglob("*.md") if "third_party" not in f.parts and ".publication-local" not in f.parts and ".git" not in f.parts]
links = 0
for file in md_files:
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
        if "://" in target or target.startswith("#"):
            continue
        path = target.split("#", 1)[0]
        links += 1
        check((file.parent / path).exists(), f"Broken local link: {file.relative_to(ROOT)} -> {path}")

manifest = json.loads((ROOT / "third_party/upstream-manifest.json").read_text(encoding="utf-8"))
for row in manifest["files"]:
    if row["disposition"] == "preserved as inert text":
        file = ROOT / "third_party/upstream-source" / (row["path"] + ".txt")
        check(file.exists(), "Missing source snapshot: " + row["path"])
        if file.exists():
            check(hashlib.sha256(file.read_bytes()).hexdigest() == row["sha256"], "Snapshot changed: " + row["path"])
license_text = (ROOT / "third_party/linkedin-skills-LICENSE").read_text(encoding="utf-8")
check(license_text == (ROOT / "integrations/LICENSE").read_text(encoding="utf-8"), "Integration license differs")
check("Copyright (c) 2026 Sergey Bulaev" in license_text, "Upstream copyright absent")
for file in ROOT.rglob("*"):
    if ".publication-local" in file.parts or ".git" in file.parts:
        continue
    check(not file.is_symlink(), "Unexpected symlink")
    check(file.suffix.lower() not in {".rtf", ".csv", ".jsonl", ".pem", ".key"}, "Potential private artifact: " + str(file.relative_to(ROOT)))
    check(file.name != ".env", "Credential file present")

print(json.dumps({"status": "FAIL" if errors else "PASS", "skill_count": len(skills), "python_files_parsed": len(python_files), "local_links_checked": links, "inventory_entries": len(manifest["files"]), "errors": errors}, indent=2))
raise SystemExit(1 if errors else 0)
