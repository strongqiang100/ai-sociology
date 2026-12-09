<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-zh-dark.jpg">
    <img src="assets/hero-zh-light.jpg" alt="AI社会学：看 AI 的变化，找人的位置" width="100%">
  </picture>
</p>

<p align="center">
  <strong>简体中文</strong> · <a href="README.en.md"><strong>English</strong></a>
</p>

<p align="center">
  <a href="#十个判断">十个判断</a> ·
  <a href="#2026-年的变化和证据">变化和证据</a> ·
  <a href="#怎么用">怎么用</a> ·
  <a href="#专家和技能">专家和技能</a> ·
  <a href="#关于作者">关于作者</a>
</p>

<p align="center">
  <a href="https://github.com/strongqiang100/ai-sociology/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/strongqiang100/ai-sociology/validate.yml?style=flat-square&label=%E6%A0%A1%E9%AA%8C&color=555" alt="校验"></a>
  <a href="https://github.com/strongqiang100/ai-sociology/releases/latest"><img src="https://img.shields.io/github/v/release/strongqiang100/ai-sociology?style=flat-square&label=%E7%89%88%E6%9C%AC&color=555" alt="版本"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Agent%20Skills-%E5%85%BC%E5%AE%B9-555?style=flat-square" alt="Agent Skills"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/strongqiang100/ai-sociology?style=flat-square&color=555" alt="MIT"></a>
</p>

AI 让很多事变快了：报告几分钟写完，图片随手生成，代码有人帮着补。可落到具体的人身上，情况往往没这么简单。写完的报告还得有人逐条核对，省下的时间很快被新任务填满，新工具刚学会，又出了更好用的。

这个项目想把这些变化拆开来看：哪些事真的变便宜了，省下的时间和钱到了谁手里，哪些岗位被拆开，哪些部分反而更值钱。每个判断都写了依据，也写了在什么情况下它不成立。

| 你现在关心的 | 从这里看 |
|:---|:---|
| 担心被 AI 替代，又说不清在怕什么 | [焦虑分离](skills/ai-sociology-anxiety-decomp) → [岗位扫描](skills/ai-sociology-role-scan) |
| 刚毕业或快毕业，第一份工作不好找 | [判断 01](cards/README.md#01--被挤掉的往往不是工作是第一份工作-) · [证据追踪](evidence/2026.md) |
| 工具更新太快，学什么都怕白学 | [学习时钟](theory/extensions/learning-clocks.zh-CN.md) |
| 想把这套方法装进自己的 AI 助手 | [复制提示词](prompts/README.md) · [安装说明](docs/zh/install.md) |
| 做内容，想找不贩卖焦虑的选题 | [十六张判断卡](cards/README.md) |
| 做研究，想引用、反驳或扩展 | [五卷理论](theory/README.md) · [研究协议](theory/05-research-protocol.zh-CN.md) |

## 十个判断

每张卡写清楚三件事：判断是什么，依据是什么，什么情况下不成立。图片可以直接转发。

<table>
  <tr>
    <td width="50%"><a href="cards/README.md"><img src="cards/img/zh/01.jpg" alt="判断 01"></a></td>
    <td width="50%"><a href="cards/README.md"><img src="cards/img/zh/05.jpg" alt="判断 05"></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="cards/README.md"><img src="cards/img/zh/08.jpg" alt="判断 08"></a></td>
    <td width="50%"><a href="cards/README.md"><img src="cards/img/zh/13.jpg" alt="判断 13"></a></td>
  </tr>
</table>

| | 判断 | 什么情况下不成立 | 编号 |
|:---:|:---|:---|:---|
| 01 | **被挤掉的往往不是工作，是第一份工作。** | 美国数据、相对差异，不等于总体失业 | P13 |
| 02 | **AI 不裁掉你的岗位，它拆开你的岗位。** | 深嵌在现场、关系或法律责任里的任务拆得慢 | P07 |
| 05 | **感觉变快，不等于真的变快。** | 新项目、陌生领域可能真的变快 | P01 · D003 |
| 06 | **省下的时间，不一定归你。** | 你自己能决定时间怎么用的时候 | P01 |
| 07 | **生成单价降 90%，总账可能更贵。** | 用量没有跟着涨的时候 | M08 |
| 08 | **刷题时 AI 用得越顺，考试可能越差。** | 只给提示、不给答案的工具可以避免 | 6.5 · M07 |
| 11 | **AI 陪伴能缓解孤独，不一定能解决孤独。** | 因果方向很难分清 | 6.6 |
| 13 | **Agent 越能干，能叫停它的人越值钱。** | 低风险、出错可以撤回的任务 | P14 · M04 |
| 14 | **一人公司不是一个人干完所有活，是一个人扛下所有风险。** | 有平台、保险或合作方一起分担时 | P14 |
| 16 | **AI 的速度，最终要等电网的速度。** | 能效突破或分布式能源 | P15 |

[十六张卡的全文、依据和出处](cards/README.md)

## 2026 年的变化和证据

今年 AI 最明显的变化，是从“回答问题”走向“替人做事”。技术怎么变是一回事，这些变化落在谁身上、改变了什么，是另一回事。

| 变化 | 正在发生什么 | 影响到的问题 | 判断 |
|:---|:---|:---|:---:|
| 智能体 | 从对话走向多步执行：查资料、调用工具、提交结果 | 委托出去以后，谁能叫停 | [13](cards/README.md) |
| 推理成本下降 | 斯坦福《AI Index 2025》：GPT-3.5 水平的推理成本，2022 年 11 月到 2024 年 10 月下降了 280 多倍 | 单价降了，总成本不一定降 | [07](cards/README.md) |
| 开源权重模型 | DeepSeek、Qwen 等降低了使用门槛 | 谁能用上足够强的模型 | [12](cards/README.md) |
| 具身智能 | 人形机器人和机械臂开始进入工厂、仓储和家庭 | 屏幕外的工作什么时候受影响 | [03](cards/README.md) |
| AI 陪伴 | 陪伴类应用和硬件增长很快 | 是补充现实关系，还是替代 | [11](cards/README.md) |
| 内容标识 | 国内标识办法 2025 年 9 月施行；欧盟 AI 法案；C2PA 内容凭证 | 内容来源还能不能信 | [15](cards/README.md) |
| 算力与电力 | 国际能源署预计 2030 年数据中心用电约为 2024 年两倍 | 落地速度卡在哪里 | [16](cards/README.md) |

之前写下的几个判断，今年有了一些可以对照的研究：

| 判断 | 2025–2026 年的研究 | 状态 |
|:---|:---|:---:|
| 第一份工作会更难找 | 斯坦福用 ADP 工资数据，发现年轻人在 AI 高暴露职业里出现相对就业缺口 | 🟢 初步支持 |
| 用工具做得更好，不等于学会了 | 沃顿商学院的高中数学现场实验（PNAS） | 🟢 支持 |
| 省下的时间要算净值 | METR 的随机对照实验 | 🟢 支持 |
| 陪伴可能补充，也可能替代 | 短期实验和随机对照实验结论不一致 | 🟠 有分歧 |
| 自动化会直接减少岗位 | 部分大量使用 AI 的企业，员工数反而增加 | 🔵 受到挑战 |

支持的和反对的都记下来。[完整证据表（含出处和核对等级）](evidence/2026.md) · [公开预测追踪](predictions.md)

## 怎么用

**不想安装**：打开[通用提示词](prompts/README.md)，复制一段，粘贴给任何 AI 都能用。

**装进 AI 助手**：六个技能遵循 [Agent Skills](https://agentskills.io) 开放标准。

```bash
git clone https://github.com/strongqiang100/ai-sociology.git
cp -r ai-sociology/skills/* ~/.claude/skills/      # Claude Code
cp -r ai-sociology/skills/* ~/.agents/skills/      # 通用目录
```

[各客户端安装说明](docs/zh/install.md) · [下载打包版](https://github.com/strongqiang100/ai-sociology/releases/latest)

举个例子，问一句“我做电商客服三年，会被替代吗？”

| 常见的 AI 回答 | 用岗位扫描 |
|:---|:---|
| “AI 会改变很多行业，建议你持续学习，提升软技能……” | 先把工作拆成具体任务，按任务、关系、责任三层归类，再从四个维度打分，判断是不是“看起来安全、其实只是晚一点受影响”，最后指出哪部分反而会涨价，并给一个“出现什么情况说明判断错了”的条件 |

## 专家和技能

| 你想问 | 用它 |
|:---|:---|
| 这件事真的会发生吗？ | [变量盘查](skills/ai-sociology-variable-audit) · [变量局](experts/ai-sociology-variables) |
| 我的工作还安全吗？哪部分反而会涨价？ | [岗位扫描](skills/ai-sociology-role-scan) · [拆岗](experts/ai-sociology-jobs) |
| 我到底在焦虑什么？ | [焦虑分离](skills/ai-sociology-anxiety-decomp) |
| AI 时代，人还剩下什么？ | [人的位置](skills/ai-sociology-human-position) · [人性常量](skills/ai-sociology-human-nature) |
| 这个说法值得信吗？ | [核真](experts/ai-sociology-verify) |
| 两年以后会怎样？ | [两年后](experts/ai-sociology-forecast)，每条预测都写了怎样算错 |
| 学东西总卡住；好内容看完记不住 | [问对](experts/ai-sociology-learn) · [记住](experts/ai-sociology-attention) |
| 一个难题，想听几个不同角度 | [圆桌](experts/ai-sociology-roundtable)：哲学、人性、职业、社会、焦虑、边界六个席位 |
| 用一个专家调动全部 16 份模块 | [AI社会学](experts/ai-sociology) |

[全部专家](docs/zh/03-experts.md) · [全部技能](docs/zh/05-skills.md) · [中文文档](docs/zh/README.md)

## 理论框架

| 卷 | 讲什么 |
|:---|:---|
| [第一卷 · 总纲](theory/01-foundations.zh-CN.md) | 哪些约束不会轻易改变，16 项基础原则 |
| [第二卷 · 变量图谱](theory/02-variable-atlas.zh-CN.md) | 时间、注意、情绪、稀缺等 128 个变量怎么定义、怎么测 |
| [第三卷 · 推演池](theory/03-derivation-pool.zh-CN.md) | 同样的变化为什么会走向相反的结果，64 张机制卡 |
| [第四卷 · 博弈与模型](theory/04-games-and-models.zh-CN.md) | 8 个可以自己复算的模型 |
| [第五卷 · 研究协议](theory/05-research-protocol.zh-CN.md) | 怎么检验、反驳和引用 |
| [专题 · 学习时钟](theory/extensions/learning-clocks.zh-CN.md) | 工具更新比学得还快的时候，学什么、学多深 |

![理论结构与变量领域](theory/figures/fig01-framework.zh-CN.png)

<details>
<summary>研究工具：变量组合枚举器</summary>
<br>

```bash
python3 scripts/explore_theory.py --stats
python3 scripts/explore_theory.py --variables V009 V057 V098 V097 --order 3 --limit 4
python3 scripts/check_theory.py
```

128 个变量的二至四元组合共 11,017,504 个，它们只是待研究的候选组合，不代表已经成立的因果关系。

</details>

## 主要参考

- 赫伯特·西蒙，*Designing Organizations for an Information-Rich World*，1971：信息越多，注意力越稀缺（P02）
- Brynjolfsson、Chandar、Chen，*Canaries in the Coal Mine?*，斯坦福，2025：AI 与初级岗位（判断 01）
- David Autor 等，*New Frontiers: The Origins and Content of New Work, 1940–2018*：新岗位从哪里来（判断 04）
- Daron Acemoglu、Simon Johnson，《权力与进步》，2023：技术收益怎么分配（判断 10）
- Hamsa Bastani 等，*Generative AI without guardrails can harm learning*，PNAS，2025（判断 08）
- METR，资深开发者 AI 效率随机对照实验，2025（判断 05）
- Arvind Narayanan、Sayash Kapoor，*AI as Normal Technology*，2025（判断 13）
- 费孝通，《乡土中国》；项飙关于“附近”的讨论：理解关系网络的变化（第一卷 6.6）
- 斯坦福 HAI，*AI Index 2025*；国际能源署，*Energy and AI*，2025

完整文献见 [REFERENCES.md](theory/REFERENCES.md)，2025–2026 年的研究和核对状态见[证据追踪](evidence/2026.md)。

## 关于作者

<table>
  <tr>
    <td width="32%" valign="top"><img src="assets/author.jpg" alt="作者" width="100%"></td>
    <td valign="top">

我做过云计算的业务，也在智能硬件领域做过产品推广，之后很长一段时间在做 STEAM 教育和人工智能素质教育。现在主要做 AI 内容生产和跨境出海交付。

这个项目是在工作里慢慢攒下来的。看到一条 AI 新闻或者一个预测，我习惯先拆开看：它依赖什么条件，卡在哪一环，会影响到谁，再决定信几分。

这里的每个判断都写了“出现什么情况说明我错了”。有不同看法，欢迎直接提。

  </td>
  </tr>
</table>

## 参与

- 发现反例，或者觉得某个判断有问题：[提 Issue](https://github.com/strongqiang100/ai-sociology/issues/new/choose)
- 帮忙核对证据表里标 **B** 的条目，补上原文和 DOI：[证据追踪](evidence/2026.md)
- 贡献说明：[CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md) · [行为准则](CODE_OF_CONDUCT.zh-CN.md) · [安全策略](SECURITY.zh-CN.md) · [更新记录](CHANGELOG.zh-CN.md)

觉得有用的话，点个 ⭐ 让更多人看到。

---

<sub>引用：AI社会学（2026）。《AI社会学：人的有限性、生成的扩张与社会秩序的重组》。请标注章节或命题编号 · [CITATION.cff](CITATION.cff) · 文本与代码采用 [MIT](LICENSE) 许可</sub>
