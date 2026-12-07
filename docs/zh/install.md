# 安装说明

[← 返回首页](../../README.md) · [不想安装？用通用提示词版](../../prompts/README.md) · [English install guide](../06-install.md)

本仓库有两类资产：

| 类型 | 位置 | 适用客户端 |
|---|---|---|
| **技能**（6 个） | [`skills/`](../../skills) | 遵循 [Agent Skills](https://agentskills.io) 开放标准的客户端，如 Claude Code、Codex、Gemini CLI、Cursor 等 |
| **专家 / 专家团**（8 个） | [`experts/`](../../experts) | WorkBuddy / CodeBuddy 专家市场 |

所有内容都是普通 Markdown，**不安装也能直接阅读**。

---

## 一、安装技能

每个技能是一个包含 `SKILL.md` 的文件夹，复制到客户端的技能目录即可。

```bash
git clone https://github.com/strongqiang100/ai-sociology.git
cd ai-sociology
```

然后按你使用的客户端选择目标目录：

| 客户端 | 个人目录（所有项目可用） | 项目目录（只在当前项目可用） |
|---|---|---|
| 通用约定 | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| Cursor | — | `.cursor/skills/` |

```bash
# 例：安装全部 6 个技能到 Claude Code 个人目录
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse skills\* "$HOME\.claude\skills\"
```

> [!NOTE]
> 各客户端的目录约定可能随版本调整，请以对应客户端的官方文档为准。`SKILL.md` 里的 `display_name`、`description_zh` 等扩展字段，标准客户端通常会忽略。我们还没有在每个客户端上逐一实测，遇到加载问题欢迎[提交 Issue](https://github.com/strongqiang100/ai-sociology/issues/new/choose)。

安装后直接用自然语言提问即可触发，例如：

- "我做电商客服三年，会被 AI 替代吗？" → 岗位扫描
- "最近总是很焦虑，但说不清怕什么" → 焦虑拆解
- "这条新闻说某某工作两年内消失，靠谱吗？" → 变量盘查

## 二、安装专家（WorkBuddy / CodeBuddy）

1. 在 [Releases](https://github.com/strongqiang100/ai-sociology/releases/latest) 下载对应 zip。
2. 进入发布管理：专家选"专家"入口，专家团选"创建专家团"，技能选"技能"入口。
3. 上传 zip。

详细说明和常见问题见英文版 [06 · Install](../06-install.md)。

## 三、六个技能一览

| 技能 | 回答什么问题 |
|---|---|
| [变量盘查](../../skills/ai-sociology-variable-audit) | 这件事真的会发生吗？ |
| [岗位扫描](../../skills/ai-sociology-role-scan) | 我的工作还安全吗？哪部分反而会涨价？ |
| [焦虑拆解](../../skills/ai-sociology-anxiety-decomp) | 我到底在焦虑什么？ |
| [人的位置](../../skills/ai-sociology-human-position) | AI 时代人还有什么价值？ |
| [人性常量](../../skills/ai-sociology-human-nature) | 欲望、比较和羞耻会怎样变化？ |
| [社会分层](../../skills/ai-sociology-social-strata) | 谁先受益，谁承担代价？ |
