#!/usr/bin/env python3
"""Validate the public skill and plugin package using only the standard library."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "skills" / "scaffold-explanations"
errors: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        errors.append(f"Cannot read {path.relative_to(ROOT)}: {exc}")
        return ""


manifest_path = ROOT / ".codex-plugin" / "plugin.json"
try:
    manifest = json.loads(read_text(manifest_path))
except json.JSONDecodeError as exc:
    errors.append(f"Invalid plugin JSON: {exc}")
    manifest = {}

require(manifest.get("name") == "scaffold-explanations", "Plugin name is incorrect")
require(bool(re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", "")))), "Plugin version must be strict semver")
require(manifest.get("license") == "MIT", "Plugin license must be MIT")
require(manifest.get("skills") == "./skills/", "Plugin skills path must be ./skills/")
require(manifest.get("author", {}).get("name") == "HanchengQiao", "Plugin author is missing")
require(
    manifest.get("repository") == "https://github.com/HanchengQiao/scaffold-explanations",
    "Plugin repository URL is incorrect",
)
interface = manifest.get("interface", {})
for field in ("displayName", "shortDescription", "longDescription", "developerName", "category", "defaultPrompt"):
    require(bool(interface.get(field)), f"Plugin interface.{field} is required")

skill_path = SKILL_ROOT / "SKILL.md"
skill_text = read_text(skill_path)
require(skill_text.startswith("---\n"), "SKILL.md must start with YAML frontmatter")
frontmatter_parts = skill_text.split("---", 2)
frontmatter = frontmatter_parts[1] if len(frontmatter_parts) == 3 else ""
require(bool(re.search(r"(?m)^name:\s*scaffold-explanations\s*$", frontmatter)), "Skill name is incorrect")
require(bool(re.search(r"(?m)^description:\s*(?:>|\S)", frontmatter)), "Skill description is missing")
require(len(skill_text.splitlines()) <= 500, "SKILL.md exceeds the 500-line guidance")
todo_marker = "[" + "TODO:"
require(todo_marker not in skill_text, "SKILL.md contains a TODO placeholder")

metadata_text = read_text(SKILL_ROOT / "agents" / "openai.yaml")
for marker in ("display_name:", "short_description:", "default_prompt:", "allow_implicit_invocation: true"):
    require(marker in metadata_text, f"agents/openai.yaml is missing {marker}")

allowed_runtime_files = {"SKILL.md", "agents/openai.yaml"}
actual_runtime_files = {
    path.relative_to(SKILL_ROOT).as_posix()
    for path in SKILL_ROOT.rglob("*")
    if path.is_file()
}
require(
    actual_runtime_files == allowed_runtime_files,
    f"Unexpected runtime files: {sorted(actual_runtime_files - allowed_runtime_files)}",
)

eval_cases_text = read_text(ROOT / "evals" / "cases.json")
try:
    eval_data = json.loads(eval_cases_text)
except json.JSONDecodeError as exc:
    errors.append(f"Invalid eval JSON: {exc}")
    eval_data = {}
cases = eval_data.get("cases", [])
positive = [case for case in cases if case.get("expect_trigger") is True]
negative = [case for case in cases if case.get("expect_trigger") is False]
require(len(positive) >= 4, "At least four positive trigger cases are required")
require(len(negative) >= 4, "At least four negative trigger cases are required")
require(len({case.get("id") for case in cases}) == len(cases), "Eval case IDs must be unique")
require(all(case.get("prompt") and case.get("behavior") for case in cases), "Every eval case needs a prompt and behavior")
required_categories = {
    "bare_definition",
    "logic_gap",
    "indirect_trigger",
    "missing_input",
    "advanced_baseline",
    "ambiguous_environment",
    "mixed_execution_explanation",
    "direct_fact_exclusion",
    "translation_exclusion",
    "formatting_exclusion",
    "execution_exclusion",
}
actual_categories = {case.get("category") for case in cases}
require(required_categories <= actual_categories, f"Missing eval categories: {sorted(required_categories - actual_categories)}")

try:
    baseline = json.loads(read_text(ROOT / "evals" / "baseline-v1.0.0.json"))
except json.JSONDecodeError as exc:
    errors.append(f"Invalid baseline JSON: {exc}")
    baseline = {}
skill_sha256 = hashlib.sha256(skill_text.encode("utf-8")).hexdigest()
cases_sha256 = hashlib.sha256(eval_cases_text.encode("utf-8")).hexdigest()
protocol_text = read_text(ROOT / "evals" / "README.md")
protocol_sha256 = hashlib.sha256(protocol_text.encode("utf-8")).hexdigest()
require(baseline.get("release") == manifest.get("version"), "Behavioral baseline release does not match plugin version")
require(baseline.get("skill_sha256") == skill_sha256, "Behavioral baseline is stale for the current SKILL.md")
require(baseline.get("cases_sha256") == cases_sha256, "Behavioral baseline is stale for the current eval cases")
require(baseline.get("protocol_sha256") == protocol_sha256, "Behavioral baseline is stale for the current eval protocol")
baseline_cases = baseline.get("cases", [])
case_by_id = {case.get("id"): case for case in cases}
case_ids = set(case_by_id)
require(len(baseline_cases) >= 5, "At least five blind forward-test results are required")
require(len({case.get("case_id") for case in baseline_cases}) == len(baseline_cases), "Baseline case IDs must be unique")
require(all(case.get("case_id") in case_ids for case in baseline_cases), "Baseline references an unknown eval case")
require(
    all(case.get("prompt") == case_by_id.get(case.get("case_id"), {}).get("prompt") for case in baseline_cases),
    "Baseline prompt does not match its current eval case",
)
require(all(case.get("result") == "pass" for case in baseline_cases), "Every release baseline case must pass")
require(all(case.get("raw_output") and case.get("evaluator_note") for case in baseline_cases), "Baseline cases need raw output and an evaluator note")
required_baseline_categories = {
    "bare_definition",
    "indirect_trigger",
    "missing_input",
    "advanced_baseline",
    "translation_exclusion",
}
baseline_categories = {
    case_by_id.get(case.get("case_id"), {}).get("category")
    for case in baseline_cases
}
require(
    required_baseline_categories <= baseline_categories,
    f"Missing blind-test categories: {sorted(required_baseline_categories - baseline_categories)}",
)

require(read_text(ROOT / "LICENSE").startswith("MIT License"), "LICENSE is not an MIT license")
for readme in (ROOT / "README.md", ROOT / "README.en.md"):
    content = read_text(readme)
    require("$skill-installer" in content, f"{readme.name} is missing Skill Installer guidance")
    require(".agents/skills" in content, f"{readme.name} is missing the current local skill path")

private_markers = ("/" + "Users" + "/", ".codex/" + "task_gate")
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts:
        continue
    if path.suffix.lower() not in {".md", ".json", ".yaml", ".yml", ".py", ".txt"}:
        continue
    content = read_text(path)
    for marker in private_markers:
        require(marker not in content, f"Private local path leaked in {path.relative_to(ROOT)}")
    require(todo_marker not in content, f"TODO placeholder remains in {path.relative_to(ROOT)}")

if errors:
    print("Repository validation failed:", file=sys.stderr)
    for error in errors:
        print(f"- {error}", file=sys.stderr)
    raise SystemExit(1)

print(
    f"Repository validation passed ({len(cases)} eval cases, "
    f"{len(baseline_cases)} blind results, {len(actual_runtime_files)} runtime files)."
)
