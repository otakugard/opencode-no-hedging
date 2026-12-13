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
