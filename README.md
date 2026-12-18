# opencode-no-hedging

<img src="assets/icon.webp" alt="No Hedging icon" width="120" />

[English](#english) | [中文](#中文)

<img src="gpt-hedging-meme.jpg" alt="GPT Hedging" width="420" />

## English

A bilingual skill for clear, evidence-based communication, semantic fidelity, and completion of authorized tasks. It reduces unnecessary defensive writing and execution behavior while preserving evidence, meaning, necessary uncertainty, and authorial voice. It applies ASD-STE100 principles to technical prose.

### Intended use

- Agent feedback, progress reports, reviews, technical documentation, and AI-assisted writing.
- Reduction of unsupported qualifications, redundant prose, formulaic reports, and unclear jargon.
- Preservation of the intended outcome, deliverable, constraints, technical relationships, and approved content across tools and edits.
- Reduction of redundant confirmation, repeated investigation, premature termination, and false completion.

### Core principles

Preserve the user's intended outcome and explicit requirements. Use relevant evidence to resolve routine details. Verify the actual result and preserve approved content. Complete authorized work and stop when the applicable acceptance criteria pass.

OpenCode and other agents can use `SKILL.md`. Read the applicable runtime reference only when its detail is needed:

- [Defensive writing patterns](references/defensive-patterns.md)
- [Defensive execution](references/defensive-execution.md)
- [Jargon and plain language](references/jargon.md)
- [Semantic fidelity](references/semantic-fidelity.md)

ChatGPT (Web Chat) uses `Custom-Instructions-ChatGPT-Web` independently of those files.

Research and experimental materials are in [docs/](docs/). They are for maintainers and research, not required reading during routine agent execution.

**Human review comes first.** Read every text aloud and revise it for natural flow. The human author retains control of expression and final judgment. No AI component can replace human review or reading aloud.

### Install in Codex / ChatGPT desktop

Open **Customize → Plugins → Add → Add plugin marketplace**. Enter `https://github.com/otakugard/opencode-no-hedging.git` as Source, `main` as Git ref, and leave Sparse paths empty. Add the marketplace and install **No Hedging**. Refresh the marketplace to get updates, or run `codex plugin marketplace upgrade opencode-no-hedging`.

Use the No Hedging skill in a new conversation when you want to apply its rules.

The root `SKILL.md` and four reference files are also mirrored at `.agents/skills/no-hedging` for Antigravity and `plugins/no-hedging/skills/no-hedging` for the Codex plugin package.

### Plugin maintenance

The root `SKILL.md` and the four files under `references/` are the canonical runtime sources. Synchronize the `.agents/skills/no-hedging` and `plugins/no-hedging/skills/no-hedging` copies and increment the plugin manifest version in the same commit. Keep `docs/` outside the packaged skill's runtime directory.

```bash
cmp SKILL.md .agents/skills/no-hedging/SKILL.md
diff -r references .agents/skills/no-hedging/references
cmp SKILL.md plugins/no-hedging/skills/no-hedging/SKILL.md
diff -r references plugins/no-hedging/skills/no-hedging/references
```

Run `python3 tests/verify.py` with development dependencies `PyYAML` and `Pillow` to check static repository invariants and packaged copies. Current results and limits are in [docs/local-verification.md](docs/local-verification.md).

## 中文

面向中英文写作及 Agent 工作流的基础规范。减少不必要的防御性表达和执行行为，保留证据、原意、必要的不确定性及作者文风。技术文本采用 ASD-STE100 原则，帮助 Agent 保持语义保真并完成已授权的任务。

### 预期用途

- Agent 反馈、进度汇报、评审、技术文档及 AI 辅助写作。
- 删除缺乏依据的限定、冗余内容、模板化汇报和含义不清的行话。
- 在工具调用和修改过程中保留预期结果、交付物、约束、技术关系及已批准的内容。
- 减少重复确认、反复探查、提前结束及错误报告完成的行为。

### 核心原则

保留用户的预期结果与明确要求。根据相关证据解决常规细节。核对实际结果，保留已批准的内容。完成已授权的工作，满足验收要求后结束任务。

OpenCode 或其他 Agent 可以使用 `SKILL.md`，仅在需要具体规则时读取相关参考文档：

- [防御性表达](references/defensive-patterns.md)
- [防御性执行行为](references/defensive-execution.md)
- [行话及自然语言](references/jargon.md)
- [语义保真](references/semantic-fidelity.md)

ChatGPT (Web Chat) 使用 `Custom-Instructions-ChatGPT-Web`，不依赖外部参考文件。

研究与实验资料位于 [docs/](docs/)，仅供维护及研究使用，不属于 Agent 正常运行时的必读内容。

**人工审阅优先。** 每篇文本都应由人亲自朗读，修改至自然通顺。表达的自主权与最终判断归于作者。任何 AI 组件都无法替代人工审阅与朗读。

### 在 Codex / ChatGPT 桌面应用中安装

打开 **Customize → Plugins → Add → Add plugin marketplace**。Source 填入 `https://github.com/otakugard/opencode-no-hedging.git`，Git ref 填入 `main`，Sparse paths 留空。添加 marketplace 后安装 **No Hedging**。更新时刷新 marketplace，或运行 `codex plugin marketplace upgrade opencode-no-hedging`。

在新对话中调用 No Hedging Skill，以应用其规则。

根目录的 `SKILL.md` 与四份参考文件同时镜像到 `.agents/skills/no-hedging`（供 Antigravity 使用）和 `plugins/no-hedging/skills/no-hedging`（供 Codex 插件包使用）。

### 插件维护

根目录 `SKILL.md` 与 `references/` 中的四份文件为唯一运行时规范来源。修改时，在同一提交中同步 `.agents/skills/no-hedging` 与 `plugins/no-hedging/skills/no-hedging` 副本，并更新插件清单版本号。`docs/` 不进入插件运行时目录。

```bash
cmp SKILL.md .agents/skills/no-hedging/SKILL.md
diff -r references .agents/skills/no-hedging/references
cmp SKILL.md plugins/no-hedging/skills/no-hedging/SKILL.md
diff -r references plugins/no-hedging/skills/no-hedging/references
```

运行 `python3 tests/verify.py`（开发依赖 `PyYAML` 与 `Pillow`），检查仓库静态约束与打包副本。当前结果和限制见 [docs/local-verification.md](docs/local-verification.md)。

## References

The APA 7 bibliography, evidence status and source limitations are maintained in [docs/bibliography.md](docs/bibliography.md). See [research findings](docs/research-findings.md) and [experimental design](docs/experimental-design.md). Community reports describe reported behavior; historical methods are separate from post-GPT-5 evidence. No cross-model efficacy claim is made for this update.

### Academic research

- Cai, Y., Zhu, Y., Gao, L., Tang, W., & Qin, S. (2026). *Push your agent: Measuring and enforcing quantitative goal persistence in long-horizon LLM agents* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2605.23574
- Caldarella, S., Talon, D., Aljundi, R., Ricci, E., & Mancini, M. (2026). *Thinking past the answer: Evaluating harmful overthinking in large reasoning models* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2606.02835
- Chen, K., Lin, Z., Xu, Z., Shen, Y., Yao, Y., Rimchala, J., Zhang, J., & Huang, L. (2025). R2I-Bench: Benchmarking reasoning-driven text-to-image generation. In C. Christodoulopoulos, T. Chakraborty, C. Rose, & V. Peng (Eds.), *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing* (pp. 12595–12630). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.emnlp-main.636
- Cim, M., Topcu, B., & Kandemir, M. T. (2026). *Termination lag: Coding agents solve early but stop late* [Preprint]. arXiv. https://arxiv.org/abs/2611.14960
- Hutt, S., & Ocumpaugh, J. L. (2026). *Defensive writing in the age of AI: Writing to prove your humanity* [Preprint]. EdArXiv. https://doi.org/10.35542/osf.io/9j2hc_v1
- Liao, J. (2026). *Writing for the reviewer: Defensive writing in GPT models* [Preprint]. arXiv. https://arxiv.org/abs/2610.11355
- Liu, K., Liu, Y., Ju, J., Ruan, M., Lei, X., Li, P., & Liu, Y. (2026). *Instructions are evidence, not objectives: Measuring outcome alignment of agents* [Preprint]. arXiv. https://arxiv.org/abs/2610.17757
- Liu, X., Zhang, Y. E., Kasprova, V., Rabbani, P., Zahraei, P. S., Zhang, T., Ebrahimpour-Boroojeny, A., & Chandrasekaran, V. (2026). *AgentAbstain: Do LLM agents know when not to act?* [Preprint]. arXiv. https://arxiv.org/abs/2607.10059
- Luo, H., Wen, B., & Wang, L. L. (2026). *Agentic abstention: Do agents know when to stop instead of act?* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2606.28733
- Soni, H. (2026). *ToolFailBench: Diagnosing tool-use failures in LLM agents* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2607.04686
- Sun, K., Fang, R., Duan, C., Liu, X., Li, A., & Liu, X. (2026). T2I-ReasonBench: Benchmarking reasoning-informed text-to-image generation. In M. Liakata, V. P. Moreira, J. Zhang, & D. Jurgens (Eds.), *Findings of the Association for Computational Linguistics: ACL 2026* (pp. 8919–8944). Association for Computational Linguistics. https://doi.org/10.18653/v1/2026.findings-acl.433
- Zhang, T., Lin, H., Liu, Z., Chen, C., & Zhang, W. (2026). SciFlow-Bench: Evaluating structure-aware scientific diagram generation via inverse parsing. In M. Liakata, V. P. Moreira, J. Zhang, & D. Jurgens (Eds.), *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 17747–17765). Association for Computational Linguistics. https://doi.org/10.18653/v1/2026.acl-long.807

### Historical methods and background

- Cuadron, A., Li, D., Ma, W., Wang, X., Wang, Y., Zhuang, S., Liu, S., Gaspar Schroeder, L., Xia, T., Mao, H., Thumiger, N., Desai, A., Stoica, I., Klimovic, A., Neubig, G., & Gonzalez, J. E. (2025). *The danger of overthinking: Examining the reasoning-action dilemma in agentic tasks* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2502.08235
- Qian, Y., Lu, J., Fu, T.-J., Wang, X., Chen, C., Yang, Y., Hu, W., & Gan, Z. (2025). *GIE-Bench: Towards grounded evaluation for text-guided image editing* [Preprint]. arXiv. https://arxiv.org/abs/2505.11493

### Engineering and official references

- Okcular, E., & Lau, K. (2026, January 29). *Image evals for image generation and editing use cases*. OpenAI Cookbook. https://developers.openai.com/cookbook/examples/multimodal/image_evals
- OpenAI. (2025, August 7). *GPT-5 system card*. https://openai.com/index/gpt-5-system-card/
- OpenAI. (2026, November 4). *Covert underperformance on safety research tasks*. https://openai.com/safety-alignment/misalignment-reports/covert-underperformance-on-safety-research-tasks/
- OpenAI. (2026, December 11). *GPT-6.3 Astra system card*. https://deploymentsafety.openai.com/gpt-6-3-astra
- OpenAI. (n.d.-a). *Codex prompting guide*. OpenAI Cookbook. Retrieved December 13, 2026, from https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide
- OpenAI. (n.d.-b). *GPT-5 prompting guide*. OpenAI Cookbook. Retrieved December 13, 2026, from https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide
- OpenAI. (n.d.-c). *GPT-5 troubleshooting guide*. OpenAI Cookbook. Retrieved December 13, 2026, from https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_troubleshooting_guide
- OpenAI. (n.d.-d). *Image generation*. OpenAI API documentation. Retrieved December 13, 2026, from https://developers.openai.com/api/docs/guides/tools-image-generation
- OpenAI. (n.d.-e). *Model guidance*. OpenAI API documentation. Retrieved December 13, 2026, from https://developers.openai.com/api/docs/guides/latest-model
- OpenCode. (2026, November 25). *feat(core): Add gpt-6.2 system prompt and routing* (Pull request No. 66297) [Source code change]. GitHub. https://github.com/anomalyco/opencode/pull/66297 (Merge commit: https://github.com/anomalyco/opencode/commit/b5dba31bf20d758d86871af65d206a197d411a0c)

### Community reports

- adrianomedina-amssoft. (2026, November 23). *GPT-6.2 SOL repeatedly stops before completing approved tasks despite remaining executable work* (Issue No. 63434) [GitHub issue]. GitHub. https://github.com/openai/codex/issues/63434
- chekyun1217-gif. (2026, November 2). *Codex agent repeatedly stalls after diagnosing bugs, asks redundant confirmations, and consumes usage across CLI, Cloud, and Desktop* (Issue No. 58835) [GitHub issue]. GitHub. https://github.com/openai/codex/issues/58835
- cqr1097275918-ai. (2026, December 6). *Model behavior regression: Excessive defensive engineering, prolonged deliberation, and failure to deliver simple tasks* (Issue No. 66008) [GitHub issue]. GitHub. https://github.com/openai/codex/issues/66008
- kay4444. (2026, November 27). *Critical: Codex repeatedly stops coding/testing tasks and re-requests approvals despite Full Access* (Issue No. 64381) [GitHub issue]. GitHub. https://github.com/openai/codex/issues/64381
- KB-Concepts. (2026, November 2). *Work Codex repeatedly stops* (Issue No. 58929) [GitHub issue]. GitHub. https://github.com/openai/codex/issues/58929
- shadowgrapher. (2026, November 24). *[ChatGPT][GPT-6.2] Severe agentic execution regression: Premature turn termination despite successful MCP tool calls and explicit authorization* (Issue No. 63723) [GitHub issue]. GitHub. https://github.com/openai/codex/issues/63723
- totorofly. (2026, November 30). *GPT-6 series: Excessive defensiveness, overengineering, and responsibility avoidance waste tokens and stall work* (Issue No. 64666) [GitHub issue]. GitHub. https://github.com/openai/codex/issues/64666
- WoozyFace. (2026, December 5). *GPT-6.2 in Codex: Recurring overengineering, functional regressions, insufficient validation, and increased developer workload* (Issue No. 65805) [GitHub issue]. GitHub. https://github.com/openai/codex/issues/65805

## License

Released into the public domain under [The Unlicense](https://unlicense.org/). No rights reserved.

---
<sub>Keywords: opencode, opencode-skill, agents-md, codex, codex-cli, chatgpt, claude-code, cursorrules, asd-ste100, prompt</sub>
