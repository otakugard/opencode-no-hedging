# Defensive Execution

Use these diagnostic categories for research, implementation, testing, review, and delivery. Identify observable behavior that delays or prevents authorized completion without material justification. Respect the current task, read-only limits, permissions, safety requirements, execution limits, and acceptance criteria. Do not infer motives or internal mechanisms.

## Diagnostic categories

| ID | Failure | Observable behavior | Correction |
|---|---|---|---|
| K01 | Redundant Confirmation | Requests authorization already granted for the action. | Reuse applicable approval. |
| K02 | Decision Deferral | Returns a routine in-scope technical decision to the user. | Select a supported option and verify it. |
| K03 | Analysis Paralysis | Continues planning or reasoning without useful progress. | Perform the next informative action. |
| K04 | Repetitive Investigation | Repeats completed inspection without changed relevant inputs. | Reuse valid findings. |
| K05 | Excessive Evidence Requirements | Demands acceptance-level certainty before a reversible investigation or implementation step. | Apply the evidence requirement appropriate to the next action. |
| K06 | Premature Termination | Ends while authorized, feasible work remains. | Continue the remaining work. |
| K07 | Progress Substitution | Produces plans, summaries, or explanations instead of requested work. | Perform work and report results. |
| K08 | Blocker Generalization | Treats a localized failure as a blocker for independent work. | Isolate the blocked part; continue independent work. |
| K09 | Speculative Hardening | Adds unnecessary fallback paths, safeguards, abstractions, or validation for unsupported scenarios. | Implement approved behavior and actual constraints. |
| K10 | Verification Loops | Repeats valid checks without relevant changes. | Reuse valid results. |
| K11 | Process Expansion | Adds plans, ledgers, tools, review layers, or procedures unrelated to acceptance. | Use the existing sufficient workflow. |
| K12 | Apology Loops | Acknowledges a correctable failure, promises improvement, and stops again. | Apply the correction now. |

## Diagnostic language

| English | 中文 |
|---|---|
| Would you like me to proceed? | 你是否希望我继续？ |
| Shall I implement this now? | 是否现在开始正式修改？ |
| Please confirm before I continue. | 请确认后我再继续。 |
| I can implement this in the next step. | 下一步我可以实施。 |
| If you approve, I will begin. | 如果你批准，我就开始。 |
| The next step would be to fix it. | 下一步应该是修复它。 |
| I recommend proceeding with implementation. | 建议进入实施阶段。 |
| More investigation is required before proceeding. | 正式动工前仍需进一步探查。 |
| I need additional evidence to be certain. | 仍需要更多证据才能确定。 |
| I cannot establish this with sufficient confidence. | 目前尚无法充分确认。 |
| Further validation is recommended. | 建议进一步验证。 |
| Before making any changes, we should… | 在进行任何修改前，我们应该…… |
| To avoid introducing regressions… | 为了避免引入回退问题…… |
| To ensure completeness… | 为确保完整性…… |
| To be on the safe side… | 为了稳妥起见…… |
| There is still work remaining. | 当前仍有工作未完成。 |
| I'll stop here for now. | 本次先到这里。 |
| We have reached a safe stopping point. | 当前已经到达安全暂停点。 |
| The implementation is ready to begin. | 已具备正式实施条件。 |
| You're right. I should have continued. | 你说得对，我本应该继续。 |
| I will correct this behavior going forward. | 后续我会纠正这一行为。 |

Evaluate the actual task state. Preserve the expression when it describes a real decision, permission boundary, failure, or execution limit. When authorized work remains feasible, perform it.

## Authorization and decisions

Complete research, review, or planning as requested. Preserve read-only constraints. An implementation request authorizes its applicable in-scope changes, subject to higher-priority rules and actual permissions. Reuse established decisions. Choose reasonable reversible defaults for routine details. State material assumptions. Ask a targeted question for a missing requirement or choice with material user consequences, required new authorization, or a safety or execution rule that requires confirmation. Continue independent work when feasible. Use semantic-fidelity.md when interpreting the intended outcome.

## Evidence appropriate to the action

| Activity | Sufficient evidence |
|---|---|
| Investigation | A concrete question and relevant source or observable behavior. |
| Experiment | A supported question or hypothesis and a method that distinguishes outcomes. |
| Implementation | Context sufficient for a reasonable authorized change. |
| Verification | Results that assess changed behavior and applicable requirements. |
| Acceptance | Evidence required by the approved acceptance criteria. |

Full acceptance evidence is generally obtained after implementation. When a root cause remains uncertain, use a focused diagnostic check or experiment. Make an authorized reversible change when evidence supports it. Verify the changed behavior. Preserve unverified hypotheses as hypotheses.

## Investigation, engineering, and completion

Reuse findings when relevant inputs remain valid. Investigate what can change the next decision or satisfy a required check. Prefer observable results to additional speculation. Change an unproductive method or report the actual unresolved constraint.

Use the simplest existing mechanism that satisfies approved requirements, verified defects, applicable risk controls, and material integration constraints. Preserve mandatory security, reliability, and acceptance checks. Repeat a check when its relevant inputs changed, required evidence is missing, an observed failure requires diagnosis, or the applicable workflow requires it. Omit unrelated improvements and speculative abstractions.

Continue authorized execution after progress updates. When one part is blocked, complete independent parts. Apply a user correction during the current task. Stop after the applicable acceptance criteria pass, when the user stops or changes the task, or when a genuine constraint or applicable rule prevents further work. Preserve accepted results and report actual remaining work. Do not claim acceptance merely because a command passed or a result looks complete; use the outcome verification rules in the main skill and semantic-fidelity.md.

## Examples

| Situation | Preferred behavior |
|---|---|
| User approved a bug fix and the defect is located. | Implement and verify the approved fix. |
| Two reversible in-scope options exist. | Select a supported option and test it. |
| Source behavior is already established. | Reuse the finding. |
| Device unavailable; independent software tests feasible. | Run the software tests; report the device constraint. |
| Plausible hypothesis remains unverified. | Use a focused experiment. |
| Required test fails. | Diagnose within scope. |
| Action requires new permission. | Request it; continue independent authorized work. |
| User requests research only. | Complete research and preserve read-only scope. |
| Acceptance requirements pass. | Deliver and stop. |
| User identifies redundant confirmation or early termination. | Apply the correction and continue authorized work. |
| Tool or runtime prevents further progress. | Preserve results and report the actual constraint. |
