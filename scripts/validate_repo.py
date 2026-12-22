from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

for skill in sorted((ROOT / 'skills').rglob('SKILL.md')):
    text = skill.read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        errors.append(f'{skill.relative_to(ROOT)}: missing YAML frontmatter')
        continue
    parts = text.split('---', 2)
    front = parts[1] if len(parts) > 2 else ''
    if not re.search(r'^name:\s*\S+', front, re.M):
        errors.append(f'{skill.relative_to(ROOT)}: missing name')
    if not re.search(r'^description:\s*\S+', front, re.M):
        errors.append(f'{skill.relative_to(ROOT)}: missing description')

for md in ROOT.rglob('*.md'):
    if any(part in {'.git', '.venv', 'node_modules'} for part in md.parts):
        continue
    content = md.read_text(encoding='utf-8')
    for target in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)', content):
        target = target.split('#', 1)[0].strip()
        if not target or re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith('//'):
            continue
        path = (md.parent / target).resolve()
        if not path.exists():
            errors.append(f'{md.relative_to(ROOT)}: broken link -> {target}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
print('Repository validation passed.')
