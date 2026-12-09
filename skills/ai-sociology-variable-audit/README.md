# AI 社会学 · 变量盘查

**简体中文** · [English](README.en.md)

把任何一条 AI 说法、新闻、趋势或技术判断，拆成一份可追踪的八问变量清单，显式标出未知项、唯一瓶颈、观察信号与证伪条件。

## 回答的问题

「这件事会不会发生？现在入局晚不晚？这条 AI 预测靠不靠谱？它到底取决于哪几个变量？」

## 何时使用

当用户提出关于 AI 趋势、行业变化、技术落地或外部预测的判断性问题，想要可核验的依据而非拍脑袋结论时使用。若核心问题落在具体个人的岗位风险，应交由岗位扫描处理。

## 核心步骤

1. **归一化问题**：把混在一句话里的事实问题、条件问题与价值问题拆开，明确主战场在条件问题。
2. **过八问清单**：逐项填写资源、瓶颈、接入、任务替代、新稀缺、制度反应、风险归属、规模化八问；不知道就标「未知」，绝不用推测填空。
3. **定位唯一瓶颈**：从八问中只挑一个最紧的承重点并说明理由。
4. **给观察信号**：列出 3–5 个可追踪信号（看什么、多久看一次、指向什么变化）。
5. **给判词与证伪条件**：最后给出判断，并写明出现什么情况说明这个判断错了。

## 输出格式

使用 [变量盘查清单](templates/audit-sheet.md)，包含：原文抄录、问题归一化表、八问变量表（含现状/已知未知/强度/变化影响）、唯一瓶颈说明、3–5 个观察信号、判词与时间尺度及证伪条件、四级证据标注与边界提示。

## 包内文件

- 作业指导：[SKILL.md](SKILL.md)（[English](SKILL.en.md)）
- 参考资料：
  - [references/axioms-and-reasoning.md](references/axioms-and-reasoning.md) — 01 · 公理、定理与推演链
  - [references/variable-checklist.md](references/variable-checklist.md) — 02 · 变量盘查八问
  - [references/evidence-grading.md](references/evidence-grading.md) — 04 · 证据分级与引用边界
- 模板：
  - [templates/audit-sheet.md](templates/audit-sheet.md) — 变量盘查清单

## 快速安装

```bash
cp -r skills/ai-sociology-variable-audit ~/.claude/skills/
```

完整安装与其他客户端路径见 [安装指南](../../docs/zh/install.md)。
