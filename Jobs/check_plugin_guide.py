#!/usr/bin/env python3
"""Lists installed plugins, mods and skills that the guide note doesn't mention."""
import json
import sys
from pathlib import Path

home = Path.home()
claude = home / '.claude'
note = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent.parent / 'Reference/Plugins, Mods and Skills.md'

names = {key.split('@')[0] for key in json.loads((claude / 'plugins/installed_plugins.json').read_text())['plugins']}
for f in claude.glob('plugins/synced/*/*/.claude-plugin/plugin.json'):
    names.add(json.loads(f.read_text())['name'])
for base, pattern in [(claude, 'skills/*/SKILL.md'), (claude, 'skills/synced/*/*/SKILL.md'),
                      (home, 'Documents/Claude/*/.claude/skills/*/SKILL.md')]:
    names |= {f.parent.name for f in base.glob(pattern)}

text = note.read_text()
missing = sorted(n for n in names if f'`{n}`' not in text)
print('Missing from the guide: ' + ', '.join(missing) if missing else f'The guide covers all {len(names)} found on disk.')
