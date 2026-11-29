# opencode-no-hedging

[English](#english) | [中文](#中文)

<img src="gpt-hedging-meme.jpg" alt="GPT Hedging" width="420" />

## English

A bilingual prompt for reducing defensive writing while preserving evidence, meaning, necessary uncertainty, and the author's voice. It applies ASD-STE100 principles to technical prose.

### Intended use

- Agent feedback, reviews, and technical documentation.
- AI-assisted writing, including creative writing, as a baseline constraint. Combine with other AI-slop audits for complementary checks.

OpenCode or any other agent can use `SKILL.md`. ChatGPT (Web Chat) uses `Custom-Instructions-ChatGPT-Web`.

**Human review comes first.** Read every text aloud and revise it for natural flow. The human author retains control of expression and final judgment. No AI component can replace human review or reading aloud.

### Install in Codex / ChatGPT desktop

Open **Customize → Plugins → Add → Add plugin marketplace**. Enter `https://github.com/otakugard/opencode-no-hedging.git` as Source, `main` as Git ref, and leave Sparse paths empty. Add the marketplace and install **No Hedging**. Refresh the marketplace to get updates, or run `codex plugin marketplace upgrade opencode-no-hedging`.

Use the No Hedging skill in a new conversation when you want to apply its writing rules.

## 中文

减少中英文防御性写作，保留证据、原意、必要的不确定性与作者文风。技术文本采用 ASD-STE100 原则。

### 预期用途

- Agent 反馈、评审与技术文档。
- 作为创意写作等 AI 辅助文字工作的基础约束，配合其他 AI Slop 审计工具，形成互补。

OpenCode 或任何 Agent 都可以使用 `SKILL.md`，ChatGPT (Web Chat) 使用 `Custom-Instructions-ChatGPT-Web`。

**人工审阅优先。** 每篇文本都应由人亲自朗读，修改至自然通顺。表达的自主权与最终判断归于作者。任何 AI 组件都无法替代人工审阅与朗读。

### 在 Codex / ChatGPT 桌面应用中安装

打开 **Customize → Plugins → Add → Add plugin marketplace**。Source 填入 `https://github.com/otakugard/opencode-no-hedging.git`，Git ref 填入 `main`，Sparse paths 留空。添加 marketplace 后安装 **No Hedging**。更新时刷新 marketplace，或运行 `codex plugin marketplace upgrade opencode-no-hedging`。

在新对话中调用 No Hedging Skill，以应用其写作规则。

## Plugin maintenance / 插件维护

The root `SKILL.md` is the canonical source. After editing it, copy it to `plugins/no-hedging/skills/no-hedging/SKILL.md` and increment the plugin manifest version in the same commit. Verify that both files match with `cmp SKILL.md plugins/no-hedging/skills/no-hedging/SKILL.md`.

根目录 `SKILL.md` 为唯一规范来源。每次修改时，同步插件内的副本并更新插件版本号；用上述 `cmp` 命令核对两份文件。

## References

- Hutt, Stephen, and Jaclyn L. Ocumpaugh. “Defensive Writing in the Age of AI: Writing to Prove Your Humanity.” Preprint, EdArXiv, July 28, 2026. https://doi.org/10.35542/osf.io/9j2hc_v1.
- Liao, Junchi, Xiao Huang, Yucheng Liu, Jiawen Deng, and Fuji Ren. “Defensive Writing in GPT Models.” Preprint, arXiv, October 13, 2026. arXiv:2610.11355v2. https://arxiv.org/abs/2610.11355v2.

- OpenCode. “[feat(core): add gpt-6.2 system prompt and routing](https://github.com/anomalyco/opencode/pull/66297).” Pull request #66297, November 25, 2026. Merge commit [`b5dba31`](https://github.com/anomalyco/opencode/commit/b5dba31bf20d758d86871af65d206a197d411a0c). (Engineering reference.)

## License

Released into the public domain under [The Unlicense](https://unlicense.org/). No rights reserved.

---
<sub>Keywords: opencode, opencode-skill, agents-md, codex, codex-cli, chatgpt, claude-code, cursorrules, asd-ste100, prompt</sub>
