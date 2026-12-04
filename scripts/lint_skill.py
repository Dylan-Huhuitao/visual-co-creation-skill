#!/usr/bin/env python3
"""Static repository integrity check; not behavior, authorization or image proof."""
from __future__ import annotations

import re
import sys
from pathlib import Path

VERSION = "0.4.0"
CASE_COUNT = 37
REQUIRED = (
    "SKILL.md", "README.md", "CHANGELOG.md",
    "references/visual-analysis.md", "references/creative-discovery.md",
    "references/prompt-engineering.md", "references/iteration-and-evaluation.md",
    "references/model-adaptation.md", "references/experience-loop.md",
    "references/series-creation.md", "examples/two-entry-routes.md",
    "evaluations/evaluation-cases.md", "evaluations/run-log-template.md",
)

def check(root: Path) -> list[str]:
    errors = [f"Missing: {name}" for name in REQUIRED if not (root / name).is_file()]
    if errors:
        return errors
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    readme = (root / "README.md").read_text(encoding="utf-8")
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    evaluation = (root / "evaluations/evaluation-cases.md").read_text(encoding="utf-8")
    front = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
    if not front:
        errors.append("SKILL.md needs closed YAML frontmatter")
    else:
        fields = front.group(1)
        if not re.search(r"(?m)^name:\s*visual-co-creation-skill\s*$", fields):
            errors.append("Skill name mismatch")
        if not re.search(r"(?m)^description:\s*\S.+$", fields):
            errors.append("Missing description")
    if f"Version: v{VERSION}" not in skill:
        errors.append(f"SKILL.md lacks current version {VERSION}")
    if f"v{VERSION}" not in readme or f"[{VERSION}]" not in changelog:
        errors.append("README/CHANGELOG version mismatch")
    if f"v{VERSION}" not in evaluation:
        errors.append("Evaluation version mismatch")
    ids = [int(x) for x in re.findall(r"(?m)^### E(\d{2})\s+[—-]", evaluation)]
    if ids != list(range(1, CASE_COUNT + 1)):
        errors.append(f"Expected ordered unique E01–E{CASE_COUNT:02d}, got {ids}")
    for name in REQUIRED:
        if name.startswith("references/"):
            if f"({name})" not in skill:
                errors.append(f"Reference not discoverable from SKILL.md: {name}")
    for file in root.rglob("*.md"):
        if ".git" in file.parts:
            continue
        content = file.read_text(encoding="utf-8")
        for link in re.findall(r"(?<!!)\[[^\]\n]+\]\(([^)]+)\)", content):
            destination = link.split("#", 1)[0].strip().strip("<>")
            if not destination or re.match(r"^[a-z][a-z0-9+.-]*:", destination, re.I):
                continue
            if not (file.parent / destination).exists():
                errors.append(f"Broken local link: {file.relative_to(root)} -> {destination}")
    if "Wisteria Black Hole" in skill:
        errors.append("Public core hardcodes a private-user trigger")
    return errors

def main(root: Path) -> int:
    errors = check(root)
    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1
    print(f"PASS: v{VERSION}, required files, reference links, and E01–E{CASE_COUNT:02d}")
    print("NOTE: no agent behavior, authorization or image quality was tested by this check.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()))
