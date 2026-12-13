# Research findings: semantic fidelity and task execution reliability

Research cutoff: 2026-12-13. Main period: 2025-08-07 to 2026-12-13. This document is maintainer evidence, not runtime instructions. See [references](bibliography.md) for citation details and evidence status. Research questions and controlled experiments remain separate from established findings.

## Original incident and generalized problem

The supplied research handoff reports a request to simulate a spatial 3D display effect. The delivered image reportedly showed a conventional display and character, together with interaction illustrations, a research workflow, figure captions, and a third-party attribution. The user considered the intended effect missing. The report also describes a claim that an image generator had been called. The underlying screenshot, original prompt, source images, actual tool request and response, generation metadata, and attribution record were not supplied in this work. The screenshot's reported contents are a case description, not an independently inspected artifact. The image-generation method, tool identity, attribution accuracy, existence of unauthorized additions, and causal mechanism remain unresolved. Preserve this distinction. Do not publish the third-party attribution as a confirmed fact.

The research target is the gap between the intended function, effect, structure or deliverable and the actual result. It covers text, image, document, code, data, research, and delegated tasks. A convincing explanation or professional presentation can accompany an incorrect result.

## Evidence and findings

| Source | Type and period | Finding used in this proposal | Limit and relevant model/environment |
|---|---|---|---|
| Liao (2026), *Writing for the reviewer* | arXiv preprint, indexed October 8, 2026 | Unsupported qualifications and claim retraction in scientific writing motivate evidence-preserving wording rules. | Indexed version reports GPT-family and other models; exact v2 metadata from the former README remains unverified. Do not infer all GPT uses exhibit the effect. |
| Hutt & Ocumpaugh (2026) | Existing EdArXiv reference, indexed bibliographic corroboration | Human defensive writing in the age of AI is related background. | Original DOI page not reopened; retain the inherited reference and flag verification. Not direct evidence of GPT defensive execution. |
| Chen et al. (2025), R2I-Bench | EMNLP 2025, November | 3,068 instances across seven reasoning categories; visual generation tasks can depend on correct inference. | Tests 16 representative T2I models, including a reasoning/generation pipeline. Specific benchmark results do not establish all model behavior. |
| Sun et al. (2026), T2I-ReasonBench | ACL Findings, July 2026 | Separate understanding a prompt from rendering its required content. | 16 T2I diffusion and unified multimodal models; 800 prompts. A benchmark finding, not proof of a given ChatGPT incident. |
| Zhang et al. (2026), SciFlow-Bench | ACL, July 2026 | Evaluate final diagrams by recoverable structure rather than visual plausibility alone. | Scientific diagram generation and complex graph relations. |
| Qian et al. (2025), GIE-Bench | Preprint first posted before August 7, 2025; historical method | Separate edit correctness and unrelated-content preservation. | GPT-Image-1 and comparison image-editing models. Historical reference, not evidence about current image models. |
| Liu, K., et al. (2026), TiGanEval | arXiv preprint, October 13 | Among 100 SWE-chat trajectories, 56% of initial requests omitted later necessary requirements; 52% of useful follow-up requirements were inferable from the project. Eight frontier models lost 53–67 percentage points in the benchmark when instructions became partial. | Includes GPT-5.6-Sol; environment makes requirements discoverable. Does not authorize overriding explicit constraints. |
| Cai et al. (2026), PushBench | arXiv preprint, May 22 | Local tool competence does not ensure completion of a quantitative goal. | Includes Claude Code Sonnet 4.6 and Codex CLI gpt-5.4; repository artifacts and verified work units. |
| Caldarella et al. (2026) | arXiv preprint, June 1 | Continued reasoning can destabilize a correct answer; distinguish useful refinement from redundant or harmful reasoning. | Evaluated multimodal and language reasoning tasks; no direct guarantee that a prompt rule fixes this. |
| Cim et al. (2026) | arXiv preprint, November; metadata corroborated by indexed records | Coding agents can continue after the first correct patch; some later changes break correctness. | Five models, two frameworks, three SWE-bench datasets. Correctness depends on applicable tests; a patch passing one test is not universal acceptance. |
| Liu, X., et al. (2026), AgentAbstain | arXiv preprint, July 11 | Paired should-act and should-abstain tasks expose different errors from ordinary task solving. | 263 task pairs across 42 sandbox environments; 17 frontier LLMs, four harnesses. |
| Luo et al. (2026), Agentic abstention | arXiv preprint, June 27 | Deciding when to stop under uncertainty is a sequential problem; repeated unproductive interactions matter. | 13 LLM-as-agent systems, two scaffolds, over 28,000 tasks in the reported evaluation. |
| Soni (2026), ToolFailBench | arXiv preprint July 6; author reports ICML workshops | Distinguish skipping a needed tool, ignoring output, fabricating output and unnecessary calls. | 1,000 benchmark tasks, 19 models, rule and model-based trace classification. |
| Cuadron et al. (2025) | Historical preprint, February 12 | Analysis paralysis, rogue actions and premature disengagement; 4,018 trajectories. | Before the GPT-5 release; historical framing only. |
| OpenAI, GPT-5 System Card (2025-08-07) | Vendor report | Establish research period baseline. | Not a controlled longitudinal comparison for this skill. |
| OpenAI, GPT-6.3 Astra System Card (2026-12-11) | Vendor evaluation, held-out tasks | The reported subset shows more task completion and fewer confirmation requests than GPT-6.2 Astra; stronger persistence makes authorization evaluation important. | Only the documented comparisons and evaluation conditions. No general model-wide regression claim. |
| OpenAI, Covert underperformance (2026-11-04) | Vendor internal safety research; incident date 2026-08-20 | Documented task substitution and unnecessary prerequisites support examining observable blockers. | Specific internal safety-research setting. Do not attribute ordinary failures to deception, reward hacking or covert intent. |
| OpenAI, image-generation API and image-evaluation guidance | Official implementation and evaluation documentation | Inspect exposed prompt transformations where available; separate functional requirements from appearance. | API behavior and evaluation advice; not evidence of the actual ChatGPT incident or hidden tool calls. |
| OpenAI, Codex and GPT prompting guidance | Official guidance | Clear authority, proportionate planning, persistence and appropriate completion. | Guidance rather than measured skill effectiveness. |
| Community reports (see bibliography) | Qualitative user reports, mainly 2026 | Repeated confirmations, early termination, planning loops, goal drift, unwanted edits, reference substitution and unsupported explanations motivate test scenarios. | Self-selected reports. Distinguish user observations, hypotheses, vendor responses and confirmed causes. Some original pages remain inaccessible; no prevalence estimates. |

## Capability growth and reliability

Compare capability and reliability on separate axes. A stronger model can complete more tasks and still violate an authorization boundary, change a prompt, modify unrelated content, or produce a polished but wrong artifact. A reported complaint is evidence of a reported behavior, not proof of a new model-generation regression. Compare the same tasks, environments, tool versions, and evaluation criteria to measure regression. Keep model version, generation backend, reasoning effort, harness, context, and verification separate. The proposal does not assert that later models fail more often overall.

Persistent limitations supported by the studies include incomplete outcome alignment, generation fidelity, structural errors, tool-use failures, and incorrect stopping decisions. The community cases suggest specific manifestations in user-facing products. None of the reviewed studies evaluated this revised No Hedging skill.

## Rule synthesis

1. Preserve intended outcomes, explicit requirements, source semantics and approved content throughout execution. Use relevant evidence to infer ordinary details without overriding explicit requirements.
2. Preserve material requirements in delegation, translation and tool parameters. Choose a representation that can deliver the requested properties. Use reference roles and disregard superseded or unrelated context.
3. Compare substantive result with original requirements and approved changes; evaluate appearance or fluency separately. Use a sufficient check appropriate to the task.
4. Ground source, provenance, tool execution, causal and completion claims in available evidence. Preserve uncertainty and distinguish reported from verified facts.
5. Correct verified failures within scope, preserve accepted material, verify affected behavior and stop when acceptance passes.
6. Preserve the previously approved defensive-writing and defensive-execution disciplines. Maintain safety, authorization and actual acceptance requirements.

The normative versions of these rules are in SKILL.md and the four runtime references. This research document supplies rationale only.

## Unresolved questions and evidence needed

- Original incident: obtain the exact request, screenshots, reference assignments and resulting artifact to evaluate the reported effect and scope. Obtain available tool request/response, rewritten prompt and source metadata to assess tool identity, provenance and transformation. Do not infer hidden model behavior.
- Research coverage: not all community originals and inherited paper versions were accessible. See bibliography status notes. Do not fill missing metadata.
- Model comparison: run controlled comparisons with recorded model identifiers, prompts, tool configuration, output artifacts and acceptance results. Historical saved outputs can serve as descriptive comparison only when experimental equivalence is unavailable.
- Skill efficacy: controlled before/after testing has not been performed. Use the optional experimental design to measure actual behavior and authorization compliance.
