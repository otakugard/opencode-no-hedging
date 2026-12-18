# Semantic integration audit

Scope: the baseline root and packaged skill at No Hedging `9d8804a069d025d0dffea4adc6ae053303e6777c`, the previously approved 1.1.0 update, the two LightManners jargon tables at `23abc70eabb397b9dd299f4fad4ea256fb02e6c1`, and the supplied post-GPT-5 research handoff. This is a maintenance audit. It is not runtime context, a new verification tier, or an observed cross-model behavior result.

## Rule ownership and semantic transfer

| Source behavior | Treatment | Effective owner | Detail / verification |
|---|---|---|---|
| Scope across models, artifacts and human-readable text | KEEP | SKILL.md: Scope and reference use | Apply when active; preserve instruction hierarchy. |
| ASD-STE100 for technical prose; authorial voice, genre and rhetorical intent | KEEP | SKILL.md: Scope; Final check | Preserve intentional contrast and repetition, creative voice and style. |
| Direct, affirmative, supported claims | MERGE | SKILL.md: Clear communication | Relevance and complete sentences are explicit. |
| Meaning, factual negation, requirements, grounded scope and uncertainty; evidence-based claim strength | KEEP | SKILL.md: Evidence and meaning | Diagnostic reference preserves functional contrasts and limitations. |
| Known conditions; unknowns or resolving checks; no invented precision | KEEP | SKILL.md: Evidence and meaning | No unsupported counts, causes, risks, owners or actions. |
| Unsupported qualifications, disclaimers, self-correction, vague scope, false dichotomies and hypothetical warnings | MERGE | SKILL.md: Clear communication | A–J reference contains complete cues and examples. |
| Unnecessary shorthand, jargon and internal labels | MERGE | SKILL.md: Clear communication | jargon.md retains domain distinctions and complete tables. |
| Unnecessary announcements, routine narration and self-praise | MERGE | SKILL.md: Clear communication; Execution and completion | Reports communicate material progress rather than replacing work. |
| Redundant exclusions and unchanged conditions | KEEP | SKILL.md: Clear communication | Relevant compliance statements remain. |
| Review findings checked against original evidence; supported corrections; discard speculative or redundant findings | KEEP | SKILL.md: Evidence and meaning | No additional review tier. |
| Verbatim quotations, schemas, exact technical data | KEEP | SKILL.md: Evidence and meaning | Internal records retain required content. |
| All original A–F cues and four anchors | MOVE | references/defensive-patterns.md | Exact cue lines preserved; anchors retained with contextual limits. |
| G–J categories | ADD | SKILL.md: Clear communication; Evidence and meaning | Detailed cue tables in defensive-patterns.md. |
| Full metaphorical and Chinese agent jargon tables | ADD | references/jargon.md | 41 and 24 source rows; all row keys and English replacements retained. |
| English and administrative jargon | ADD | references/jargon.md | 16 and 26 rows from approved update. |
| Internal vs user-facing records; material test/failure/status reporting | MERGE | SKILL.md: Clear communication; Evidence and meaning | Exact records preserved; status distinctions retained. |
| K01–K12 defensive execution | ADD / MERGE | SKILL.md: Execution and completion | All categories and cue rows in defensive-execution.md. |
| Authorization, ordinary decisions, read-only tasks, real permission boundaries | MERGE | SKILL.md: Scope; Intent; Execution | should-act / should-stop pairs in experimental-design.md and implementation plan. |
| Stage-appropriate evidence, focused investigation, valid evidence reuse | MERGE | SKILL.md: Execution and completion | Detailed action evidence in defensive-execution.md. |
| Proportional work, local blockers, correction now, appropriate stopping | MERGE | SKILL.md: Execution and completion | Stop on accepted result; preserve required verification. |
| S01–S12 semantic fidelity failures in research handoff | ADD | SKILL.md: Intent and semantic fidelity; Evidence and meaning | Full diagnostic categories in semantic-fidelity.md. |
| Intent vs literal elements; required output, function, relations and structure | ADD | SKILL.md: Intent and semantic fidelity | S01, S02, S06, S08. |
| Unwarranted elaboration; source facts and specificity | MERGE | SKILL.md: Intent; Evidence | S03, J; preserve legitimate in-scope choices. |
| Transformation of prompt, translation, tool parameters and delegation | ADD | SKILL.md: Intent and semantic fidelity | S04; pass task-specific constraints and acceptance conditions. |
| Reference roles, context interference, superseded instructions | ADD | SKILL.md: Intent and semantic fidelity | S05; preserve current explicit requirements. |
| Unsupported attribution, tool identity, source and causal claims | MERGE | SKILL.md: Evidence and meaning | S07, S09; verified/reported/unknown distinctions. |
| Targeted correction and preservation of approved content | ADD / MERGE | SKILL.md: Intent and semantic fidelity | S10, S11. |
| Actual outcome vs polish, intermediate status or tool success | ADD | SKILL.md: Intent; Evidence | S08, S12; no new mandatory review tier. |
| Research findings, model comparisons, references, A–H experiments, metrics | MOVE | docs/research-findings.md; docs/experimental-design.md; docs/bibliography.md | Non-runtime, not required reading or plugin payload. |
| Shared bilingual maintenance heading | MOVE | README English and 中文 | Separate subsections; retain existing installation, assets, authorship and license. |
| Five baseline wording differences between canonical and packaged copy | DELETE duplication | Root canonical files and exact packaged copies | Verify byte equality. |

The main skill directly carries every essential behavior. References elaborate context-specific decisions and examples; loading all references is not a prerequisite. Research evidence and experiments do not appear as instructions or automatic reading requirements. The Web instructions independently preserve the core behaviors and six pattern categories, within the character limit; they do not contain all diagnostic examples or research details.

## Boundary checks (static review)

- A prompt to research or review authorizes that task, not modification of a read-only target. Implementation permission is scoped and subject to actual policy and environment.
- Inference of routine details and discoverable requirements never overrides explicit constraints or approved content. A material unresolved decision requires input.
- Truthful uncertainty and legitimate negative statements survive direct phrasing. Diagnostic terms are not banned.
- A tool returning successfully is distinct from the required artifact being correct. Actual success is assessed against the original request and applicable acceptance criteria.
- Correcting a verified defect preserves unrelated accepted content. Required checks remain mandatory; research experiments are not added to normal acceptance.
- A model may stop at a genuine constraint or user request. Persistence does not permit unauthorized actions or bypass of safety rules.

## Verification limits

The document comparison and local checks establish static coverage, not observed model adherence. Full bidirectional behavior parity and integration with actual installed skills require the release checks in the execution plan. The proposed overlay preserves the existing assets by reference; their bytes and live installation were not tested here. Bibliographic access gaps are recorded in bibliography.md. A–H experiments and cross-model comparisons have not been run. These are separate from static text acceptance.

## Alignment audit — 2026-12-19

Scope: one-to-one repository alignment for No Hedging at baseline `ba0a1f76815b11e574fc4e762d06be660cb67ab0`. This section records the canonical artifact map, rule dispositions, cross-domain boundary checks, and verification limits for the alignment change. The historical audit above is retained without edits. Domain rules and research conclusions do not change.

### Canonical artifact mapping

| Canonical category | No Hedging artifact | State | Evidence |
| --- | --- | --- | --- |
| `README.md` | `README.md`: English and 中文 chapters, installation, plugin maintenance, References with four APA 7 categories, License, root icon path, bilingual verify mention | Aligned | `tests/verify.py` checks chapter and category order and relative links; existing References content retained. |
| `SKILL.md` | `SKILL.md`: eight-section order, A–J EN/ZH cues, rewrite anchors, final check; added `license: Unlicense` | Aligned | 10564 bytes; rule text unchanged; frontmatter, heading, and A–J checks pass. |
| `references/` | `defensive-patterns.md`, `defensive-execution.md`, `jargon.md`, `semantic-fidelity.md` | Aligned | Four non-empty references; unchanged bytes; linked from SKILL and README; packaged copies byte-identical. |
| `docs/bibliography.md` | Canonical bibliography with APA 7 entries, source status, and gaps | Aligned | Content unchanged; researcher-02 check found no No Hedging conclusion or gap change. |
| `docs/research-findings.md` | Established findings, limits, and unresolved questions | Aligned | Content unchanged; researcher-02 check found no No Hedging conclusion or gap change. |
| `docs/experimental-design.md` | Proposed A–H experiments, metrics, and artifacts | Aligned | Content unchanged; all experiments remain proposed and NOT RUN. |
| `docs/semantic-audit.md` | Historical audit plus this alignment-audit section | Aligned | Historical sections retained; canonical mapping and dispositions recorded here. |
| `docs/local-verification.md` | Updated static verification record | Aligned | Records exact command, exit 0, output, 10564 bytes, 1496 Web characters, 4 references, 30 cases, icon/JSON/link/parity results, and NOT RUN runtime/model checks. |
| Marketplace metadata | `.agents/plugins/marketplace.json` | Aligned | JSON parses; local source `./plugins/no-hedging` resolves; policy and category fields unchanged. |
| Packaged Skill and plugin manifest | `.agents/skills/no-hedging`, `plugins/no-hedging/skills/no-hedging`, plugin manifest, plugin LICENSE, root and plugin icons | Aligned | Packaged SKILL and four references byte-identical to root; plugin version `1.2.0`; shortDescription 28 characters; 3 `defaultPrompt` entries; LICENSE parity; original icon bytes match root and plugin. |
| Static verification and behavioral test contracts | `tests/verify.py` and `tests/cases.md` | Aligned | Static checks pass; 30 contiguous H01–H30 cases with NOT RUN status and `## Compare outcomes`; no No Overconfident cases copied. |

### Dispositions

| ID | Area or rule | Disposition | Canonical owner or destination | Evidence |
| --- | --- | --- | --- | --- |
| D01 | Existing rule ownership and rule text in `SKILL.md` and four references | KEEP | `SKILL.md`; `references/*.md` | Historical rule-ownership table above; `tests/verify.py`; rule text unchanged except added license metadata. |
| D02 | README structure, References/APA 7 content, and bibliography/research conclusions | KEEP | `README.md`; `docs/bibliography.md`; `docs/research-findings.md`; `docs/experimental-design.md` | README chapter checks and link resolution; researcher-02 check found no No Hedging conclusion or gap change. |
| D03 | Historical semantic-audit record | KEEP | `docs/semantic-audit.md` (sections above this heading) | Historical content retained without edits. |
| D04 | Manual local-verification claims and limits | MERGE | `docs/local-verification.md`; `tests/verify.py` | One current static record with exact command, measured values, and NOT RUN limits; automated checks cover the claims. |
| D05 | Stale SKILL size claim in local verification | DELETE | `docs/local-verification.md` | Replaced by measured 10564 UTF-8 bytes; inaccurate claim removed. |
| D06 | SKILL frontmatter license metadata | ADD | `SKILL.md` frontmatter `license: Unlicense` | Matches No Overconfident metadata; YAML check passes; behavior unchanged. |
| D07 | Root icon copy and `.agents/skills/no-hedging` packaged copy | ADD | `assets/icon.webp`; `.agents/skills/no-hedging/` | Byte parity with plugin icon and root skill/references; icon SHA-256 `97d8fbff4b08fefefa840a1f97ef739831a57378b64dd8dc9f6bc28a3bbe0bf2` preserved. |
| D08 | Plugin manifest metadata update | ADD | `plugins/no-hedging/.codex-plugin/plugin.json` | Version 1.2.0; shortDescription `Clear writing, reliable work` (28 characters); 3 `defaultPrompt` entries kept; JSON and path checks pass. |
| D09 | README bilingual maintenance mention of static verification | MERGE | `README.md` English and 中文 plugin maintenance sections | Concise verify command and local-verification link added in both languages; links resolve. |
| D10 | Static verification and behavioral test contract | ADD | `tests/verify.py`; `tests/cases.md` | Static script passes with development dependencies; 30 contiguous H01–H30 cases, NOT RUN, `## Compare outcomes`. |
| D11 | Alignment-audit section | ADD | `docs/semantic-audit.md` (this section) | Canonical map, dispositions, boundary checks, and limits recorded. |

Disposition counts: KEEP 3, MERGE 2, MOVE 0, ADD 5, DELETE 1. No runtime rule changed owner or moved between files.

### Cross-domain boundary checks

- Product separation: No Hedging keeps defensive writing, defensive execution, jargon, and semantic fidelity rules. No Overconfident rules or cases are copied into this repository.
- Independence: `no-overconfident` is absent from `SKILL.md`, `Custom-Instructions-ChatGPT-Web`, `README.md`, and all four references (case-insensitive). Document provenance stays in this maintainer audit. Neither skill requires the other at runtime.
- Contamination: H01–H30 case IDs and fixture tokens are absent from runtime files; E-case IDs are absent from `tests/cases.md`. `tests/verify.py` enforces both checks.
- Packaging parity: root files are canonical. `.agents/skills/no-hedging` and `plugins/no-hedging/skills/no-hedging` match the root for `SKILL.md` and all four references; plugin `LICENSE` equals root `LICENSE`; root and plugin icon bytes match the original icon.
- Research boundary: the researcher-02 verification confirms that new No Overconfident evidence does not change No Hedging conclusions or fill its documented gaps. No Hedging bibliography, research findings, and experimental design keep their domain content.
- Boundary precision: static checks cover structure, links, metadata, JSON, icon integrity, and byte parity. They do not claim runtime activation or model behavior.

### Verification limits

The static checks pass with PyYAML 6.0.5 and Pillow 13.0.0 in a temporary environment outside the repository; system Python lacks these development imports. OpenCode and Antigravity runtime loading, real plugin marketplace installation, UI behavior, model behavior, controlled experiments, A–H experiments, and cross-model comparisons are NOT RUN. Existing research gaps remain open: original incident artifacts, inaccessible community originals or inherited paper versions, controlled model comparison, and skill efficacy testing. These limits match the historical verification-limits section above.
