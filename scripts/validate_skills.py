#!/usr/bin/env python3
"""Validate the portable Agent Skills packages in this repository."""
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    print("error: PyYAML is required (python -m pip install pyyaml)", file=sys.stderr)
    raise

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []
skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
if not skills:
    errors.append("no skills/*/SKILL.md files found")

for path in skills:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{rel}: frontmatter must start at byte 0")
        continue
    marker = "\n---\n"
    if marker not in text[4:]:
        errors.append(f"{rel}: missing closing frontmatter marker")
        continue
    end = text.index(marker, 4)
    try:
        frontmatter = yaml.safe_load(text[4:end])
    except yaml.YAMLError as exc:
        errors.append(f"{rel}: invalid YAML: {exc}")
        continue
    if not isinstance(frontmatter, dict):
        errors.append(f"{rel}: frontmatter must be a mapping")
        continue
    name = frontmatter.get("name")
    description = frontmatter.get("description")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        errors.append(f"{rel}: invalid name {name!r}")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{rel}: description is required")
    elif len(description) > 1024:
        errors.append(f"{rel}: description exceeds 1024 characters")
    if not text[end + len(marker):].strip():
        errors.append(f"{rel}: body is empty")
    if len(text) > 100_000:
        errors.append(f"{rel}: file exceeds 100,000 characters")
    if name != path.parent.name:
        errors.append(f"{rel}: frontmatter name {name!r} does not match directory")

if errors:
    print("Skill validation failed:")
    print("\n".join(f"- {error}" for error in errors))
    raise SystemExit(1)

print(f"Validated {len(skills)} skills successfully.")
