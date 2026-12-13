# Jargon and Plain Language

Use this reference for technical prose and agent reports when terminology obscures meaning. Use one established term for one concept. Name the actor, action, affected object and observable result. Replace empty verbs with identifiable actions and pseudo-precise expressions with actual units, conditions or observations. Explain unfamiliar terms when needed. Apply the same criteria to unlisted expressions.

Preserve valid domain terminology, exact code symbols, paths, identifiers, commands, measurements, protocol states, raw evidence and quotations. Preserve source precision and actual approval requirements. Use the entries as diagnostic cues, not a blacklist. Choose a replacement only when it preserves meaning.

## Metaphorical jargon

The following terms require revision when borrowed across domains and the concrete referent is unclear. Preserve their valid technical use. For example, immersive and full screen describe different properties; choose only the actual property.

| Term | Home domain | Plain Chinese | Concrete English |
|---|---|---|---|
| 泳道 | BPMN flowcharts | 队列、通道、分区、任务组、责任范围、列 | queue, channel, partition, task group, responsibility boundary, column |
| 闭环 | control systems | 完整流程、退出条件、反馈回路 | complete flow, exit condition, feedback loop |
| 赋能 | business copy | 提供能力、支持、授权 | provide capability, support, authorize |
| 抓手 | general | 入口、杠杆、控制点 | entry point, lever, control point |
| 沉淀 | chemistry | 保存、记录、归档、积累 | save, record, archive, accumulate |
| 打通 | general | 连接、集成、解除阻塞 | connect, integrate, remove the blocker |
| 拉通 | general | 统一、协调、确认 | unify, coordinate, confirm |
| 对齐 | layout, data | 确认、达成一致、检查 | confirm, agree, check (when it means a meeting) |
| 收敛 | math, animation | 统一、减少、稳定、合并 | unify, reduce, stabilize, merge |
| 归一 | data processing | 统一名称、合并 | unify the names, merge |
| 颗粒度 | data | 粒度、精度、详细程度 | granularity, precision, level of detail |
| 心智 | psychology | 理解、预期 | understanding, expectation |
| 体感 | general | 使用体验、响应速度 | experience, response speed |
| 触达 | marketing | 送达、通知、覆盖 | deliver, notify, reach |
| 漏斗 | analytics | 转化路径、分阶段流程 | conversion path, staged flow |
| 底层逻辑 | general | 原因、原理、约束 | cause, principle, constraint |
| 顶层设计 | policy | 总体方案、架构方案 | overall plan, architecture plan |
| 飞轮 | business model | 增长循环 | growth loop |
| 护城河 | business strategy | 竞争优势、壁垒 | competitive advantage, barrier |
| 卡点 | general | 阻塞问题、检查点 | blocker, checkpoint |
| 痛点 | product research | 问题、用户困难 | problem, user difficulty |
| 爽点 | general | 令人满意的体验 | satisfaction point |
| 组合拳 | general | 组合措施、分阶段方案 | combined measures, staged plan |
| 全链路 | general | 完整流程、端到端流程 | full flow, end to end |
| 全栈 | engineering roles | 完整技术栈 | full technology stack |
| 一键 | UI copy | 一次操作、自动执行 | one action, automatic |
| 无缝 | general | 不间断、无需切换 | without interruption, without a switch |
| 丝滑 | general | 流畅 | smooth |
| 极致 | marketing | 最高、最佳（注明依据） | best, highest |
| 沉浸式 | AR, VR | 沉浸式、全屏（按实际属性） | immersive, full screen |
| 颠覆式 | innovation theory | 根本性变化、替代 | fundamental change, replacement |
| 场景化 | general | 按使用场景组织 | by scenario, scenario-based |
| 体系化 | general | 系统化、完整 | systematic, complete |
| 平台化 | business planning | 建立平台、提供共享服务 | build a platform, provide a shared service |
| 中台 | enterprise architecture | 共享服务层 | shared service layer |
| 治理 | data governance | 管理、清理、标准化 | manage, clean up, standardize |
| 编排 | containers, workflows | 调度、协调 | schedule, coordinate |
| 使能 | telecom | 支持、提供能力 | support, provide capability |
| 反哺 | general | 反馈、支持 | feed back, support |
| 兜底 | general | 备用路径、默认路径、错误退出 | fallback path, default path, error exit |
| 垫片 | mechanical | 轻量适配层、兼容层 | thin adapter, compatibility layer |

## Chinese agent feedback jargon

| Avoid in unclear user-facing prose | Plain Chinese replacement | Meaning to retain |
|---|---|---|
| 冲刺验收、冻结验收 | 本次任务验收、已确认的验收要求 | State the accepted scope. |
| 审计终判、复审计 | 最终审计结果、重新检查 | State who checked and what passed. |
| 收口、勾选收口 | 完成该任务、在计划中标记完成 | Name the completed action. |
| 闭证、逐条闭证 | 逐项补齐证据并复查 | Name the evidence and check. |
| 携带项 | 待处理问题 | State the remaining work. |
| 记录态 | 已记录的检查结果 | State the actual result or status. |
| 全绿、测试全过 | 相关测试全部通过（附数量，如有） | Preserve scope, counts, failures and skips. |
| 定向切片 | 与本次改动有关的测试 | State the tested scope. |
| 基线口径 | 比较用的起始提交、统计方式 | Name the commit or counting rule. |
| 哈希载荷、证据载荷 | 证据文件及其文件校验值 | Name the files and hashes. |
| 解锁动作 | 下一步操作 | State the required action. |
| 推送腿 | 向指定远端推送的步骤 | Name the remote and Git action. |
| 逐位吻合、预测吻合 | 测量结果符合指定数值 | State actual and target values. |
| 防伪恒色 | 冻结前后颜色一致 | State the visual check. |
| 簿记阶段 | 写入工作记录时 | Name the work performed. |
| 评审框定、事实收敛 | 评审对严重度判断不同、复核结果一致 | State the concrete disagreement or agreement if known. |
| 接线、打通（软件任务） | 接入指定功能、完成连接 | Name the code or feature. |
| 五语言入档、问题入档 | 将五种语言的结果写入记录、记录问题 | Name the written record. |
| 本轮最有价值的验证、自然归一 | 直接报告复核结果 | Remove self-evaluation and rhetorical endings. |
| 哈希 | 文件校验值、内容校验值、Git 提交编号 | Name the actual value and purpose. |
| 夹具 | 测试数据、测试文件、测试环境、预设测试条件 | Name the actual test inputs or setup. |
| 断言 | 检查条件、预期结果、测试所验证的行为 | State the condition and expected result. |
| 映射 | 对应关系 | Name both objects and their relationship. |
| 套件 | 测试组、一组相关测试 | Name the tested behavior and scope. |

## English agent feedback jargon

| Expression | Concrete replacement |
|---|---|
| Evidence closure | Complete and verify the required evidence. |
| Proof payload | Evidence files and their checksums. |
| Targeted slice | Tests that cover the changed behavior. |
| Green across the board | State which tests passed. |
| Push leg | Push to the named Git remote. |
| Bookkeeping phase | Record the relevant results. |
| Carryover item | Remaining task or unresolved defect. |
| Unlock action | Next required action. |
| Gate satisfied | State which acceptance criteria passed. |
| Wiring completed | State which component or function was connected. |
| Fact convergence | State the findings on which reviewers agree. |
| Zero execution | No tests ran. |
| Assertion coverage | State the conditions that the tests verify. |
| Fixture parity | State which test inputs remain identical. |
| Mapping correctness | State which objects correspond correctly. |
| Suite validation | State which behaviors were tested and the results. |

## Administrative and defensive jargon

| Expression | Preferred treatment |
|---|---|
| 相关负责人进一步确认 | Name the actual decision and owner when known. |
| 后续持续关注 | State the required observation or action. |
| 建议进一步评估 | State the actual question and reason. |
| 持续跟进 | Name the required follow-up. |
| 阶段性成果 | State the completed work. |
| 形成有效支撑 | State the actual effect. |
| 完善相关机制 | State what changed. |
| 进一步加强 | State the specific correction. |
| 风险可控 | State the identified risk and control. |
| 潜在影响需关注 | State the identified effect or uncertainty. |
| 已成功完成相关工作 | State what was completed. |
| 具备后续推进条件 | State the next authorized action. |
| 安全暂停点 | State the actual stopping condition. |
| 证据尚未闭合 | State the missing evidence and its relevance. |
| 具备实施条件 | Begin implementation when authorized. |
| 待用户确认后继续 | Identify the decision or permission requiring confirmation. |
| 尚需进一步探查 | State the unresolved question and next informative check. |
| Pending stakeholder alignment | State the unresolved decision. |
| Moving forward | State the next relevant action. |
| Further validation recommended | State the missing evidence or test. |
| Risk remains manageable | State the actual risk and mitigation. |
| Operational readiness achieved | State the verified operating conditions. |
| Comprehensive validation completed | State the checks performed and results. |
| Safe stopping point | State the actual stopping condition. |
| Ready for implementation | Begin implementation when authorized. |
| Awaiting confirmation | Identify the required decision or permission. |

## Examples

- 进行优化: state the actual change.
- 实现收敛: state what became stable, smaller, or consistent.
- 完成治理: state what was corrected or standardized.
- “318 loop checks / 38 cases 全绿，四条映射校验通过。” → “38 个测试场景中的 318 项检查全部通过，四项对应关系检查通过。” Name the behaviors and objects when known.
- “门禁全绿，零执行。” → “本次检查未执行测试。” Preserve any separately established command result. Do not infer test success.
- “夹具哈希一致，证据复用成立。” → State the matching checksums and established reuse decision. Preserve the conditions for reuse.
- “The SHA-256 hash of the file matches the expected value.” Keep the precise technical meaning.
- “测试断言检查恢复前后的时间记录是否一致。” Keep the established technical term.

For corrected writing examples, see defensive-patterns.md. For authorization and completion decisions, see defensive-execution.md. For actual artifact or task fidelity, see semantic-fidelity.md.

Source of the first two tables: LightManners, `docs/glossary.md`, commit `23abc70eabb397b9dd299f4fad4ea256fb02e6c1`. Project-specific process definitions and design terminology are outside this general-purpose reference. Chinese equivalents and additional English and administrative examples are proposed extensions.
