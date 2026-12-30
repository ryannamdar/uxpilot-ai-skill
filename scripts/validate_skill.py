from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "SKILL.md",
    "README.md",
    "references/research-and-synthesis.md",
    "references/flows-wireframes-and-design-systems.md",
    "references/usability-accessibility-and-validation.md",
    "LICENSE",
]

def fail(message):
    print(f"ERROR: {message}")
    sys.exit(1)

for relative in REQUIRED:
    if not (ROOT / relative).is_file():
        fail(f"Missing required file: {relative}")

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
match = re.match(r"^---\s*\n(.*?)\n---\s*\n", skill, re.S)
if not match:
    fail("SKILL.md must start with YAML frontmatter.")

frontmatter = match.group(1)
name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", frontmatter, re.M)
description = re.search(r"^description:\s*(.+?)\s*$", frontmatter, re.M)
if not name or name.group(1) != "uxpilot-ai-skill":
    fail("Frontmatter name must be uxpilot-ai-skill.")
if not description or not description.group(1).strip():
    fail("Frontmatter description must be non-empty.")
if len(description.group(1).strip()) > 1024:
    fail("Frontmatter description must be at most 1024 characters.")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
if not re.search(r"^#\s+.+", readme, re.M):
    fail("README.md must contain a top-level heading.")

for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", readme):
    if target.startswith(("http://", "https://", "mailto:", "#")):
        continue
    local = target.split("#", 1)[0].split("?", 1)[0]
    if local and not (ROOT / local).exists():
        fail(f"README link does not resolve: {target}")

print("Skill structure and README links are valid.")
