from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"
errors = []
skill_names = set()
skill_dirs = []

def markdown_links(markdown: str):
    """Yield local Markdown link targets; images are intentionally excluded."""
    for match in re.finditer(r"(?<!!)\\[[^\\]]+\\]\\(([^)]+)\\)", markdown):
        raw_target = match.group(1).strip()
        # Ignore optional Markdown link titles after a quoted or angle-bracket URL.
        if raw_target.startswith("<") and ">" in raw_target:
            raw_target = raw_target[1:raw_target.index(">")]
        else:
            raw_target = raw_target.split(maxsplit=1)[0] if raw_target else ""
        parsed = urlsplit(raw_target)
        if parsed.scheme or parsed.netloc:
            continue
        target_path = unquote(parsed.path)
        if target_path:
            yield target_path

# Validate skill frontmatter and unique, unnumbered installed names.
for skill_file in sorted(SKILLS_ROOT.rglob("SKILL.md")):
    skill_dir = skill_file.parent.resolve()
    skill_dirs.append(skill_dir)
    markdown = skill_file.read_text(encoding="utf-8")

    if not markdown.startswith("---\\n"):
        errors.append(f"{skill_file.relative_to(ROOT)}: missing YAML frontmatter")
        continue

    parts = markdown.split("---", 2)
    frontmatter = parts[1] if len(parts) > 2 else ""
    name_match = re.search(r"^name:\\s*([^\\s#]+)", frontmatter, re.M)
    if not name_match:
        errors.append(f"{skill_file.relative_to(ROOT)}: missing name")
    else:
        name = name_match.group(1).strip("'\\\\"")
        if re.match(r"^\\d", name):
            errors.append(f"{skill_file.relative_to(ROOT)}: skill name must not start with a number: {name}")
        if name in skill_names:
            errors.append(f"{skill_file.relative_to(ROOT)}: duplicate skill name: {name}")
        skill_names.add(name)

    if not re.search(r"^description:\\s*\\S+", frontmatter, re.M):
        errors.append(f"{skill_file.relative_to(ROOT)}: missing description")

# Validate every relative Markdown link in the repository.
for markdown_file in sorted(ROOT.rglob("*.md")):
    if any(part in {".git", ".venv", "node_modules"} for part in markdown_file.parts):
        continue
    markdown = markdown_file.read_text(encoding="utf-8")
    for target in markdown_links(markdown):
        resolved = (markdown_file.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{markdown_file.relative_to(ROOT)}: broken link -> {target}")

# Critical install check: no Markdown file shipped inside a skill may link
# outside that skill's own directory, even if the target exists in the repo.
for skill_dir in skill_dirs:
    for markdown_file in sorted(skill_dir.rglob("*.md")):
        markdown = markdown_file.read_text(encoding="utf-8")
        for target in markdown_links(markdown):
            resolved = (markdown_file.parent / target).resolve()
            try:
                resolved.relative_to(skill_dir)
            except ValueError:
                errors.append(
                    f"{markdown_file.relative_to(ROOT)}: link escapes installed skill folder -> {target}"
                )
                continue
            if not resolved.exists():
                errors.append(
                    f"{markdown_file.relative_to(ROOT)}: missing bundled skill resource -> {target}"
                )

if errors:
    print("\\n".join(errors))
    sys.exit(1)

print(f"Repository validation passed ({len(skill_dirs)} skills checked).")
