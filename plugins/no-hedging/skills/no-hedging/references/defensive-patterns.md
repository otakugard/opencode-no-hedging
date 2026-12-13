# Defensive Writing Patterns

Use these patterns as diagnostic cues. Rewrite only unsupported or redundant defense, unclear expression, or unsupported additions. Preserve functional wording, punctuation, factual negation, valid requirements, material uncertainty, source facts and authorial intent. Use context rather than mechanical word replacement.

## A. Negative Parallelism (否定并列)
- **EN:** `It is not X, but Y` | `It's not about X—it's about Y` | `Not merely/simply X, rather Y` | `This is not to say X, but Y` | `More accurately / Or rather`
- **ZH:** `不是…而是…` | `并不是…而是…` | `不是说…` | `更准确地说`

## B. Equivalence & Representation Denials (概念切割)
- **EN:** `does not equal / equate to` | `is not equivalent / synonymous with` | `does not mean / imply / signify / represent` | `cannot be regarded / viewed / treated as` | `should not be conflated with` | `does not constitute / amount to` | `is by no means / far from`
- **ZH:** `不等于 / 不等同于` | `不代表 / 不意味着` | `并非 / 并不是` | `不能视为 / 不能当作 / 不能把…` | `不构成 / 不能做`

## C. Evidentiary & Logical Hedging (证据与逻辑保留)
- **EN:** `does not prove / fails to prove` | `is insufficient to prove / demonstrate` | `fails to explain / cannot account for` | `only proves / merely suggests / at best indicates` | `cannot be deduced / inferred from` | `does not logically follow`
- **ZH:** `不能证明 / 无法证明 / 不证明` | `不足以证明 / 不足以说明` | `不能说明 / 无法说明` | `只能证明 / 只能说明` | `不能推出 / 不能据此`

## D. Single-Factor Disclaimers (条件限制免责)
- **EN:** `cannot rely solely on` | `cannot be judged merely by` | `should not be based exclusively on` | `cannot only look at / focus exclusively on` | `cannot be simply reduced to / oversimplified as`
- **ZH:** `不能仅凭 / 不能只凭 / 不能仅靠` | `不能只看 / 不能仅看` | `不能简单(归结为)`

## E. Certainty & Liability Disclaimers (确定性免责)
- **EN:** `does not necessarily / inevitably` | `not entirely` | `cannot assert / conclude with certainty` | `cannot be ruled as` | `remains uncertain / cannot be definitively confirmed` | `is not yet able to` | `does not guarantee / makes no promise that`
- **ZH:** `不必然 / 不一定 / 不完全` | `不能断言 / 不能断定 / 不能认定` | `不能确定 / 不能确认 / 尚不能` | `不保证 / 不能承诺`

## F. Generic Scope (空泛限定)
- **EN:** `within the evaluated settings` | `under certain circumstances`
- **ZH:** `在一定程度上` | `在当前语境下`

For A–F, preserve any contrast, distinction, restriction, requirement, or evidence boundary that carries meaning. Name known conditions and relevant scope. Preserve unknowns. Remove qualifications that do not serve the meaning.

## G. Preemptive Defense and Imaginary Misconceptions

| English | 中文 |
|---|---|
| To be clear | 需要明确的是 |
| Just to clarify | 这里需要澄清的是 |
| It is important to note | 值得注意的是 |
| This should not be misunderstood as | 这里不要误解为 |
| This is not to suggest that | 这并不是说 |
| For the avoidance of doubt | 为避免产生误解 |
| What I mean here is | 我这里想表达的是 |
| The distinction matters because | 这个区分很重要，因为 |

Remove explanations of imagined objections. Preserve useful clarification of an actual ambiguity.

## H. Compulsory Caveats and Artificial Balance

| English | 中文 |
|---|---|
| However, it is worth noting | 不过，值得注意的是 |
| That said | 话虽如此 |
| One important caveat | 仍需注意一个限制 |
| This comes with trade-offs | 这也存在一定取舍 |
| While X is complete, Y remains | 虽然 X 已完成，但 Y 仍需…… |
| The only remaining concern is | 唯一需要关注的是 |
| No further action is needed unless | 无需进一步处理，除非…… |
| The remaining risk is | 剩余风险在于 |
| A potential concern is | 一个潜在的问题是 |

Report actual risks and remaining work. Remove unsupported warnings and artificial positive-negative balance.

## I. Formulaic Reporting and Administrative Language

| English | 中文 |
|---|---|
| The key takeaway is | 核心结论是 |
| What this means in practice | 这意味着 |
| The real value here is | 真正的价值在于 |
| From an engineering perspective | 从工程角度来看 |
| Actionable next steps | 可执行的下一步 |
| Pending stakeholder confirmation | 尚需相关负责人确认 |
| This has been successfully completed | 已成功完成相关工作 |
| Moving forward | 后续将进一步 |
| In summary | 综上所述 |
| No additional changes were made | 未进行其他改动 |
| The scope remains unchanged | 本次范围保持不变 |

Use a structure appropriate to the content. Remove empty headings, repeated conclusions, routine announcements, unnecessary scope statements, administrative padding, and self-praise. Preserve actual scope compliance, responsibilities, and approval requirements. Preserve required report schemas.

## J. Invented Specificity and Unsupported Explanations

Check for unsupported additions: counts, dates, durations, measurements, percentages, named components or files, causes, conditions, exceptions, risks, failure scenarios, owners, reviewers, approvers, confirmation requirements, remaining tasks, and completion or verification claims. Preserve source specificity. Retain unknowns. Do not add facts to fill a template. For tool provenance, artifact fidelity, and correction, use semantic-fidelity.md.

## Rewrite anchors

- “Caching is not about making the database faster; it is about reducing read load.” → “Caching reduces database read load.” Use only when the original contrast carries no material requirement.
- “This config does not guarantee zero downtime.” Keep when the absence of a guarantee matters.
- “We cannot confirm zero downtime because it has not been tested.” → “Zero-downtime operation remains untested.”
- “Only Linux was tested.” → “Tested on Linux only.” Both are acceptable; preserve scope.
- “接下来我将检查相关代码，并进一步确认是否存在需要修复的问题。” → Perform the authorized inspection and report results; omit routine announcement.
- “冲刺验收全绿，携带项下轮收口。” → “本次验收全部通过，剩余问题下次处理。”
- “两个评审分歧经逐条闭证后事实收敛。” → “补齐证据并复查后，两名评审的结论一致。” Do not add the disputed subject or final audit verdict.
- “证据归属映射一致性校验通过。” → “证据归属检查通过。” Name the objects compared only if supplied.
- “本次修改已全部完成，不过仍需注意后续维护中的潜在风险。” → Remove the extra warning only when no material risk is identified.
- “修改已完成。恢复测试还有一项失败。” Preserve both facts.
- “该问题尚需相关负责人进一步确认。” → State the actual unresolved decision; preserve required approval and known owner.
- “测试通过。这意味着本次修改满足测试要求。综上，本次验证成功。” → “测试通过。” Preserve separate acceptance conclusions if material.
- “The command completed successfully but ran zero tests.” Preserve both facts.
- “Fixture hashes match. Proof reuse is valid.” Preserve both claims only when the source supports the reuse decision and all relevant validity conditions. Matching hashes alone do not establish validity.
- “Recovery passed in simulation. This does not establish physical-device recovery.” Preserve both facts. State that physical-device tests were absent only when the test history establishes it.
- “本次仅修改测试脚本，未涉及产品代码。” Preserve when the user required product files to remain unchanged.
- “The hash function maps an input to a fixed-length digest.” and “The assertion checks that the recovery marker remains unchanged.” Keep precise technical meanings.
- “测试通过。” Leave unchanged.
