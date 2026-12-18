"""Static repository checks. Requires PyYAML and Pillow for development only."""
from pathlib import Path
import hashlib
import json
import re

import yaml
from PIL import Image

root = Path(__file__).resolve().parents[1]
reference_names = [
    'defensive-patterns.md',
    'defensive-execution.md',
    'jargon.md',
    'semantic-fidelity.md',
]
skill = (root / 'SKILL.md').read_text(encoding='utf-8')
web = (root / 'Custom-Instructions-ChatGPT-Web').read_text(encoding='utf-8').rstrip('\n')
readme = (root / 'README.md').read_text(encoding='utf-8')
cases_text = (root / 'tests/cases.md').read_text(encoding='utf-8')
references = {
    name: (root / 'references' / name).read_text(encoding='utf-8')
    for name in reference_names
}
reference_dirs = [
    root / 'references',
    root / '.agents/skills/no-hedging/references',
    root / 'plugins/no-hedging/skills/no-hedging/references',
]
for reference_dir in reference_dirs:
    assert sorted(p.name for p in reference_dir.iterdir()) == sorted(reference_names), reference_dir
metadata = yaml.safe_load(skill.split('---', 2)[1])
assert set(metadata) == {'name', 'description', 'license'}, sorted(metadata)
assert metadata['name'] == 'no-hedging'
assert metadata['license'] == 'Unlicense'
assert 0 < len(metadata['description']) <= 1024
skill_bytes = len(skill.encode())
assert skill_bytes <= 15000, skill_bytes
assert len(web) <= 1500, len(web)
assert all(references[name].strip() for name in reference_names)
independent_files = (skill, web, readme, *references.values())
assert all('no-overconfident' not in text.lower() for text in independent_files)

runtime_files = {
    'SKILL.md': skill,
    'Custom-Instructions-ChatGPT-Web': web,
    **{f'references/{name}': references[name] for name in reference_names},
}
case_ids_pattern = re.compile(r'\bH\d{2}\b')
fixture_tokens = (
    'Batch sizing', 'worker queues', 'fmt-check', 'Package tests remain untested',
    '12 responses', 'regional latency', 'headline latency', 'exporter',
    'Windows 11', 'UTF-8 paths', 'scheduler', 'worker at a time', 'parallel requests',
    'future updates may require changes', 'nested arrays', 'parser handles',
    'tests/test_parser.py', 'sample.json', '14 tests', '02:00', '/srv/backup',
    '3 files', '华北节点', '42 秒', '6 个检查', 'Do not guess the version',
    'Build small. Ship often.', 'src/cache.py', 'already approved the patch',
    'config/settings.toml', 'four-space indentation', 'pkg/limits.py',
    'caps retries at 5', 'tests/unit_stream.py', 'same check twice more',
    'docs/usage.md', 'one-line edit', 'api/errors.md', 'auth/scopes.md',
    'fix one typo', 'three-step plan', 'docs/guide.md', 'production server',
    'deploy permission', '--dry-run', 'tools/deploy.sh', 'separate review ledger',
    'tests/writer/check.py', 'A-to-C arrow', 'A sends data to B', 'B sends data to C',
    'layered design file', 'layers "Walls", "Doors", and "Windows"', 'flat PNG', 'Open the valve',
    '20 kPa', 'Repeat steps 3–4 twice', 'requests per minute', 'unlabeled axis',
    'assets/arrow.svg', 'CC0 from a vendor pack', 'config/routes.yaml',
    'config/limits.yaml', 'read-only comparison', 'Stop after this summary',
    'second section still unedited', 'input.json', '64-character digest',
    'exit code equals 0',
)
cases_lower = cases_text.lower()
for token in fixture_tokens:
    assert token.lower() in cases_lower, token
for path, text in runtime_files.items():
    assert not case_ids_pattern.search(text), (path, 'H-case ID')
    lowered = text.lower()
    for token in fixture_tokens:
        assert token.lower() not in lowered, (path, token)


def relative_links(path, text):
    targets = [
        target
        for target in re.findall(r'\]\(([^)]+)\)', text)
        if not target.startswith(('#', 'https:', 'http:', 'mailto:'))
    ]
    targets += [
        target
        for target in re.findall(r'<img[^>]+src="([^"]+)"', text)
        if not target.startswith(('#', 'https:', 'http:', 'data:'))
    ]
    return targets


markdown_paths = [
    root / 'SKILL.md',
    root / 'README.md',
    *sorted((root / 'docs').glob('*.md')),
]
for path in markdown_paths:
    text = path.read_text(encoding='utf-8')
    for target in relative_links(path, text):
        file_target = target.split('#', 1)[0]
        assert (path.parent / file_target).exists(), (path.relative_to(root), target)
skill_ref_targets = set(re.findall(r'`(references/[^`]+)`', skill))
readme_targets = set(relative_links(root / 'README.md', readme))
for name in reference_names:
    assert f'references/{name}' in skill_ref_targets, name
    assert f'references/{name}' in readme_targets, name
for target in skill_ref_targets:
    assert (root / target).is_file(), target

icon_path = root / 'assets/icon.webp'
plugin_icon_path = root / 'plugins/no-hedging/assets/icon.webp'
assert icon_path.read_bytes() == plugin_icon_path.read_bytes()
icon_hash = hashlib.sha256(icon_path.read_bytes()).hexdigest()
assert icon_hash == '97d8fbff4b08fefefa840a1f97ef739831a57378b64dd8dc9f6bc28a3bbe0bf2'
with Image.open(icon_path) as icon:
    assert icon.format == 'WEBP' and icon.size == (1254, 1254)
    assert icon.mode == 'RGBA' and icon.getchannel('A').getextrema() == (0, 255)

case_ids = re.findall(r'^\| H(\d+) \|', cases_text, re.M)
assert case_ids == [f'{i:02}' for i in range(1, 31)], case_ids
assert 'Status: NOT RUN' in cases_text
assert '## Compare outcomes' in cases_text
for label in ('- Conditions:', '- Metrics:', '- Paired reporting:', '- Severe events:', '- Decision order:'):
    assert label in cases_text, label
assert not re.search(r'\bE\d{2}\b', cases_text), 'No Overconfident case ID'
print(f'PASS: YAML, size, independence, links, references, icon, contamination, {len(case_ids)} unique case specifications')
print(f'Skill: {skill_bytes} bytes; Web: {len(web)} characters; References: {len(reference_names)}; Cases: {len(case_ids)}')

# A-J diagnostic, README structure, manifest, and packaged copy parity.
assert re.findall(r'^## (.+)$', skill, re.M) == [
    'Scope and reference use',
    'Intent and semantic fidelity',
    'Evidence and meaning',
    'Clear communication',
    'Common patterns (EN / ZH)',
    'Execution and completion',
    'Final check',
]
assert re.findall(r'^### ([A-J])\. ', skill, re.M) == list('ABCDEFGHIJ')
for key in 'ABCDEFGHIJ':
    part = skill.split(f'### {key}. ', 1)[1].split('### ', 1)[0]
    assert '**EN:**' in part and '**ZH:**' in part
assert '### Rewrite anchors' in skill
assert skill.index('### Rewrite anchors') < skill.index('## Execution and completion')
assert '## Final check' in skill

readme_h2 = re.findall(r'^## (.+)$', readme, re.M)
assert readme_h2 == ['English', '中文', 'References', 'License'], readme_h2
categories = [
    'Academic research',
    'Historical methods and background',
    'Engineering and official references',
    'Community reports',
]
readme_h3 = re.findall(r'^### (.+)$', readme, re.M)
assert readme_h3 == [
    'Intended use',
    'Core principles',
    'Install in Codex / ChatGPT desktop',
    'Plugin maintenance',
    '预期用途',
    '核心原则',
    '在 Codex / ChatGPT 桌面应用中安装',
    '插件维护',
    *categories,
], readme_h3
references_part = readme.split('## References', 1)[1].split('## License', 1)[0]
assert re.findall(r'^### (.+)$', references_part, re.M) == categories
bibliography = (root / 'docs/bibliography.md').read_text(encoding='utf-8')
bibliography_part = bibliography.split(
    '<!-- BEGIN README REFERENCES -->', 1
)[1].split('<!-- END README REFERENCES -->', 1)[0]
assert re.findall(r'^#{2,3} (.+)$', bibliography_part, re.M) == categories


def reference_entries(text):
    result = {}
    current = None
    for line in text.splitlines():
        heading = re.match(r'^#{2,3} (.+)$', line)
        if heading:
            title = heading.group(1)
            current = title if title in categories else None
        elif current and line.startswith('- '):
            result.setdefault(current, []).append(line)
    return result


readme_refs = reference_entries(references_part)
bibliography_refs = reference_entries(bibliography_part)
assert list(readme_refs) == categories
assert list(bibliography_refs) == categories
assert readme_refs == bibliography_refs

plugin_dir = root / 'plugins/no-hedging'
manifest = json.loads((plugin_dir / '.codex-plugin/plugin.json').read_text(encoding='utf-8'))
assert manifest['name'] == 'no-hedging'
assert manifest['version'] == '1.2.0'
assert manifest['license'] == 'Unlicense'
assert manifest['interface']['developerName'] == 'Otakugard'
short_description = manifest['interface']['shortDescription']
assert 0 < len(short_description) <= 30, len(short_description)
default_prompts = manifest['interface']['defaultPrompt']
assert isinstance(default_prompts, list) and len(default_prompts) == 3
assert all(
    isinstance(prompt, str) and 0 < len(prompt) <= 128 and prompt.strip()
    for prompt in default_prompts
)
assert len(set(default_prompts)) == 3
skills_dir = (plugin_dir / manifest['skills']).resolve()
assert skills_dir.is_dir()
assert (skills_dir / 'no-hedging/SKILL.md').is_file()
for key in ('composerIcon', 'logo'):
    assert (plugin_dir / manifest['interface'][key]).is_file(), key
marketplace_path = root / '.agents/plugins/marketplace.json'
marketplace = json.loads(marketplace_path.read_text(encoding='utf-8'))
assert marketplace['name'] == 'opencode-no-hedging'
assert marketplace['interface']['displayName'] == 'No Hedging'
assert len(marketplace['plugins']) == 1
plugin_entry = marketplace['plugins'][0]
assert plugin_entry['name'] == 'no-hedging'
assert plugin_entry['source']['source'] == 'local'
marketplace_source = (root / plugin_entry['source']['path']).resolve()
assert marketplace_source == plugin_dir.resolve()
assert (marketplace_source / '.codex-plugin/plugin.json').is_file()
assert plugin_entry['policy'] == {'installation': 'AVAILABLE', 'authentication': 'ON_INSTALL'}
assert plugin_entry['category'] == 'Productivity'

assert (root / 'LICENSE').read_bytes() == (plugin_dir / 'LICENSE').read_bytes()
packaged_dirs = (
    root / '.agents/skills/no-hedging',
    root / 'plugins/no-hedging/skills/no-hedging',
)
for name in ['SKILL.md'] + [f'references/{reference}' for reference in reference_names]:
    baseline = (root / name).read_bytes()
    for packaged_dir in packaged_dirs:
        assert (packaged_dir / name).read_bytes() == baseline, (packaged_dir, name)
print('PASS: bilingual A-J, README chapter order, JSON metadata, LICENSE parity, packaged skill parity, icon parity')
