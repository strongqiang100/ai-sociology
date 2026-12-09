# 贡献指南

**简体中文** · [English](CONTRIBUTING.md)

感谢你考虑参与贡献。这是一个知识与分析框架项目，衡量贡献的标准是**能否让推理更扎实**，而不是字数多少。

- [行为准则](#行为准则)
- [可以怎么参与](#可以怎么参与)
- [开始之前](#开始之前)
- [新增或修改知识模块](#新增或修改知识模块)
- [修改专家包或技能包](#修改专家包或技能包)
- [校验](#校验)
- [提交规范](#提交规范)
- [Pull Request 流程](#pull-request-流程)

---

## 行为准则

本项目遵循 [贡献者公约（Contributor Covenant）](CODE_OF_CONDUCT.zh-CN.md)。参与讨论或提交内容即视为同意遵守。如遇不当行为，请按行为准则中的方式反馈。

---

## 可以怎么参与

| 方向 | 具体做什么 |
| :--- | :--- |
| **新的情境类分册** | 工作现场 · 城市与日常生活 · 语言与表达 · 制度与规则 |
| **数据锚点** | 提供**带出处和年份**的公开数据，替换文中的“待核实”占位项 |
| **框架漏洞与反例** | 指出模块间的矛盾、失效的交叉引用、经不起推敲的判断或现实反例 |
| **翻译与双语校对** | 改善中英文表达，或扩展其他语言版本 |
| **工程校验** | 为 `scripts/validate.py` 或 `scripts/check_theory.py` 增加检查项 |
| **文档改进** | 更清晰的说明、更好的使用案例、修正笔误 |

---

## 开始之前

```bash
git clone https://github.com/<your-name>/ai-sociology.git
cd ai-sociology
python3 --version      # 需要 3.9+
python3 -m pip install pyyaml   # 仅严格 YAML 检查需要
```

除了改错别字之外，动手写之前建议先开一个 Issue 对齐思路，避免返工。

---

## 新增或修改知识模块

知识模块位于：

```text
experts/ai-sociology/skills/ai-sociology-framework/references/
```

### 必备结构

每个模块开头必须用一段引用，说明它与主结论的关系：

```markdown
# 13 · 教育与学习分册

> **和主结论的关系**：知识在变便宜，但“我想知道什么”并没有变便宜。AI 可以替你回答问题，不能替你提出问题。
```

正文顺序：

1. 一张分类或对比表，拆开人们平时习惯混为一谈的概念
2. 两到三个可操作的判断工具（基于判据，而不是空泛的清单）
3. 一张常见误判或失效诊断表
4. **硬边界**（合规、心理、投资、专业领域边界）
5. 一句收束回主线的结语

### 写作红线

| 规则 | 原因 |
| :--- | :--- |
| **不能省去开头的“和主结论的关系”** | 少了这一句，分册就会退化成泛泛的行业手册，这不是本项目的定位 |
| **不能把推测写成规律** | 标明 `[假设]` 并给出可验证的条件 |
| **每条预测都必须写证伪条件** | 否则只是表态，不是预测 |
| **每个数字都要带出处和年份** | 找不到就写“待核实”，**绝不估算编造** |
| **带齐边界声明** | README 里对应的适用边界必须出现在分册中 |
| **不把结构性问题归结为个人努力不够** | 这是本项目最核心的底线 |

### 写完之后必须登记（最容易漏掉的一步）

```text
1. experts/ai-sociology/skills/ai-sociology-framework/SKILL.md   → 加入导航表（同步更新 SKILL.en.md）
2. experts/ai-sociology/agents/ai-sociology.md                   → 加入能力清单（同步更新 ai-sociology.en.md）
3. experts/ai-sociology/README.md                                → 加入知识库目录（同步更新 README.en.md）
4. docs/zh/02-framework.md 与 docs/02-framework.md               → 加入总览
```

> **只写进 `references/` 却没有登记进导航表的分册，AI 永远不会去读，等于白写。** 如果只能记住一件事，请记住这一步。

---

## 修改专家包或技能包

### 专家包目录结构

```text
<expert-id>/
├── .codebuddy-plugin/plugin.json   # 必填字段见下
├── agents/<expert-id>.md           # YAML 头部 + 正文
├── avatars/expert.png              # 512x512，<= 500 KB，PNG 或 JPG
├── settings.json                   # 仅专家团队需要：{"agent": "<领衔专家 id>"}
└── skills/<skill>/                 # 内置知识库
```

`plugin.json` 必填字段：`name`（小写连字符格式）· `version` · `author{name,email}` · `agents` · `skills` · `expertType` · `agentName` · `displayName{en,zh}` · `profession{en,zh}` · `displayDescription{en,zh}`（中文 40–50 字）· `avatar` · `categoryId` · `defaultInitPrompt` · `tags`（严格 3 个）· `quickPrompts`（严格 3 个）。

**专家团队额外要求**：`teamInfo{leadAgent,memberAgents}` · `members[]` 中**每个成员同时填写 `name` 和 `displayName`** · `profession` 必须与 `displayName` **完全一致**。

### 技能包目录结构

```text
<skill-id>/
├── SKILL.md
├── references/     # 可选
├── templates/      # 可选
└── scripts/        # 可选
```

**技能包内最多支持两级目录**——`skill/references/x.md` 已经是最深层级。头部格式：

```yaml
---
name: your-skill-name        # 小写字母、数字与连字符
display_name: AI社会学 · 你的技能
display_name_en: AI Sociology · Your Skill
description: 做什么以及触发语
description_zh: 简短中文说明
description_en: short English summary
version: 1.0.0
author: AI 工作台
disable-model-invocation: false
user-invocable: true
---
```

### 最容易导致上传失败的三个 YAML 坑

| 坑 | 后果 | 改法 |
| :--- | :--- | :--- |
| `name:value` 冒号后没空格 | 解析失败 | 冒号后固定留一个空格 |
| 值外层套引号 `"..."` | 经常导致平台解析失败 | 不加引号；中文标点无需引号 |
| **值里面出现英文冒号加空格**（`... end with: a trend`） | `mapping values are not allowed here` | 改用破折号 `—` 或中文冒号 |

`scripts/validate.py` 会检查这三项，但**建议本地装上 PyYAML 跑一遍真正的 `yaml.safe_load()`**——正则本身拦不住所有边界情况。

### 触发边界

如果你在已有领域新增技能，必须在各自的 `description` 里写清**互斥的触发语**，并同步更新 README 里的路由表。两个技能抢同一个触发语，结果往往是谁也调不准。

---

## 校验

```bash
python3 scripts/validate.py            # 校验全部资产包
python3 scripts/validate.py --quiet    # 仅返回退出码（CI 用）
python3 scripts/check_theory.py        # 校验理论数据、双语编号、链接与模型算例
```

提 PR 前请确保以上校验全部通过。CI 也会自动跑同样的命令。

---

## 提交规范

遵循 [Conventional Commits](https://www.conventionalcommits.org/)：

```text
<type>(<scope>): <subject>

type   feat | fix | docs | refactor | chore | ci | style
scope  framework | expert | skill | docs | ci
```

示例：

```text
feat(framework): add module 17 on accountability at work sites
fix(skill): remove colon inside frontmatter value in social-strata
docs(expert): register module 16 in the main expert navigation table
```

如果改动影响到平台上架的资产包，请**递增包内 `version`**，并在 `CHANGELOG.md` 与 `CHANGELOG.zh-CN.md` 中做好记录。

---

## Pull Request 流程

1. 基于最新的 `main` 分支变基
2. 运行 `python3 scripts/validate.py` 与 `python3 scripts/check_theory.py`，确保全部通过
3. 按 PR 模板填写变更说明
4. 每个 PR 只做一件逻辑独立的事

审核顺序：

- 是否真正提升了推理质量，而不只是堆字数？
- 开头是否交代了和主结论的关系？
- 事实、机制、引文与假设是否清楚区分？
- 适用边界是否带齐？
- 是否已登记到所有导航表？
- 是否完成脱敏？

### 脱敏检查清单

公开版本中不得出现：

- [ ] 真实姓名，或中英文公司名
- [ ] 任职履历或雇主名称
- [ ] 本机绝对路径
- [ ] 内部文档名或私有链接
- [ ] 客户、渠道或报价信息
- [ ] 足以定位到具体个人的地域细节

---

## 有问题？

欢迎直接开 [Issue 或讨论](https://github.com/strongqiang100/ai-sociology/issues)。
