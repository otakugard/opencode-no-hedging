# Local static verification

Recorded 2026-12-19 for the No Hedging repository at baseline `ba0a1f76815b11e574fc4e762d06be660cb67ab0` plus the alignment change. This record covers static checks only.

## Command and result

Development-only imports are PyYAML 6.0.5 and Pillow 13.0.0 in a temporary virtual environment outside the repository. System `python3 tests/verify.py` exits 1 with `ModuleNotFoundError: No module named 'yaml'`; this is a missing development dependency, not a content failure.

Command from the repository root:

```text
env PYTHONDONTWRITEBYTECODE=1 /private/var/folders/t0/z82zfqds6bndkbqdxty5pt5h0000gn/T/opencode/implementer-05-venv-20261219/bin/python tests/verify.py
```

Exit code: 0. Output:

```text
PASS: YAML, size, independence, links, references, icon, contamination, 30 unique case specifications
Skill: 10564 bytes; Web: 1496 characters; References: 4; Cases: 30
PASS: bilingual A-J, README chapter order, JSON metadata, LICENSE parity, packaged skill parity, icon parity
```

## Checked values

- Main skill: 10564 UTF-8 bytes, 119 lines. Frontmatter keys: `name: no-hedging`, `description`, `license: Unlicense`.
- Web instructions: 1496 characters after trailing newline strip; 1497 characters with the final newline.
- References: the root and both packaged reference directories contain exactly the four canonical files, non-empty and linked from `SKILL.md` and `README.md`; `README.md` reference entries match `docs/bibliography.md` across the four categories.
- Behavioral cases: [tests/cases.md](../tests/cases.md) has 30 contiguous IDs H01–H30, status `NOT RUN`, and `## Compare outcomes` with conditions, metrics, paired reporting, severe events, and decision order. [tests/verify.py](../tests/verify.py) checks the same invariants.
- Links: all relative Markdown and image links in `SKILL.md`, `README.md`, and `docs/*.md` resolve.
- A–J format: headings A–J in order, each with `**EN:**` and `**ZH:**` cues; `### Rewrite anchors` and `## Final check` present.
- README order: English, 中文, References (Academic research, Historical methods and background, Engineering and official references, Community reports), License. The bilingual maintenance sections name `.agents/skills/no-hedging` and `plugins/no-hedging/skills/no-hedging`, include `cmp`/`diff -r` parity commands for both copies, and include the `python3 tests/verify.py` check and this record.
- JSON metadata: plugin manifest parses; version `1.2.0`; developerName `Otakugard`; shortDescription 28 characters; three unique `defaultPrompt` entries of 87, 94, and 96 characters (each 1–128); skills, composerIcon, and logo paths resolve. Marketplace parses; local source resolves to `plugins/no-hedging`; policy and category fields are unchanged.
- Negative probes: in disposable repository copies outside this repository, `tests/verify.py` exits 1 for an extra reference file (root or either packaged copy), a changed README reference entry, a duplicate `defaultPrompt`, and a 129-character `defaultPrompt`.
- Packaging and icon: `SKILL.md` and the four references are byte-identical across the root, `.agents/skills/no-hedging`, and `plugins/no-hedging/skills/no-hedging`. Plugin `LICENSE` equals root `LICENSE`. Root `assets/icon.webp` equals the plugin icon bytes; WEBP 1254×1254 RGBA with alpha range (0, 255); SHA-256 `97d8fbff4b08fefefa840a1f97ef739831a57378b64dd8dc9f6bc28a3bbe0bf2`.
- Rule and reference invariants: diagnostic categories A–J (10), K01–K12 (12), S01–S12 (12); jargon row counts 41 metaphorical and 24 Chinese agent feedback rows, plus 16 English and 26 administrative extension rows; six bilingual pattern line pairs. Rule prose is unchanged; frontmatter adds `license: Unlicense`.
- Research and bibliography: the researcher-02 check found no new evidence that changes No Hedging conclusions or fills its documented gaps. Original incident artifacts, inaccessible community originals or inherited paper versions, controlled model comparison, and skill efficacy testing remain open. `docs/bibliography.md`, `docs/research-findings.md`, and `docs/experimental-design.md` keep their existing content.

## NOT RUN

- OpenCode and Antigravity runtime loading, real plugin marketplace installation, and UI behavior: NOT RUN.
- Model behavior, controlled experiments, A–H experiments, and cross-model comparisons: NOT RUN. All cases in `tests/cases.md` remain NOT RUN. No model-wide efficacy claim is made.

## Limits

Static text checks do not establish runtime installation or model behavior. Bibliographic access gaps remain documented in [docs/bibliography.md](bibliography.md).
