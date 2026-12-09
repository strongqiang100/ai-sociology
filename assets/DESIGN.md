# 墨印 · Ink & Seal

AI社会学的视觉语言 · The visual language of AI Sociology

---

## 设计哲学 · Philosophy

**一页纸，是有限的。** 古籍的版框把文字收在一个看得见的边界里：双边、界行、版心、鱼尾。边界不是束缚，而是让每一个字都有位置。这正是本项目研究的问题：当生成没有边界，人的时间和注意力仍然有边界。所以我们的每一张图都从一个版框开始，像一页被认真刻印、反复校对过的书。

A page is finite. Classical Chinese woodblock books held text inside a visible frame — double borders, column rules, a centre fold, the "fish-tail" mark. The frame is not a cage; it gives every character a place. That is the subject of this project: generation is unbounded, human time and attention are not. Every image here begins with a frame, like a page carved and proofread with patient care.

**墨为体，朱为眼。** 画面只用两种颜色说话：墨蓝承载全部信息，朱砂只出现一次，落在印章或一个关键数字上。克制让唯一的红色有了重量。纸张保留细微的纤维颗粒，提醒读者这是手工的、被人看过的东西，而不是流水线上的光滑图像。

Ink carries the body; vermilion is the eye. Ink blue holds all information. Vermilion appears once — on a seal or a single decisive figure — and restraint gives it weight. The paper keeps a faint fibre grain: a sign that a person has handled this, not a frictionless machine surface.

**古今对读。** 竖排的古典引文与横排的现代研究并置：庄子与西蒙，荀子与当代经济学。两种排版方向在同一页里交汇，像两种时间尺度在同一个问题上相遇。中文用宋体的骨架，英文用加拉蒙的笔意，编号用等宽字体，让 P01、V009、D003 像档案的索引一样清楚。

Ancient and modern in dialogue. Vertical classical quotations sit beside horizontal modern research — Zhuangzi beside Simon, Xunzi beside contemporary economics. Two reading directions meet on one page, as two time scales meet on one question. Song-style serifs for Chinese, Garamond for English, monospace for identifiers so that P01, V009 and D003 read like an archive index.

**每一处都经得起细看。** 对齐、留白、字距和层级都经过反复调整；没有任何元素越出版框，没有任何文字彼此重叠。图像全部由代码生成，可以复现、修改和审阅，正如本项目的每一条判断都可以被检验。

Everything should survive close inspection. Alignment, margins, tracking and hierarchy are refined until nothing crosses the frame and nothing collides. All images are rendered from code so they can be reproduced, revised and reviewed, just as every judgment here can be tested.

---

## 规范 · Specification

| 元素 · Element | 规范 · Spec |
|---|---|
| 纸 · Paper | `#F3EEE3`，细纤维颗粒 · fine fibre grain |
| 墨 · Ink | `#1C2638` |
| 朱 · Vermilion | `#B83A24`，每幅只用一处 · once per image |
| 灰 · Muted | `#77706A` |
| 暗色 · Dark | 底 `#121417`，字 `#E8E1D3`，朱 `#D4563D` |
| 中文标题 · CJK display | Noto Serif SC（思源宋体）Black / SemiBold |
| 中文正文 · CJK text | Noto Sans SC（思源黑体）Regular |
| 英文 · Latin | EB Garamond Regular / Italic / SemiBold |
| 编号 · Identifiers | JetBrains Mono |
| 母题 · Motifs | 双边版框、界行、鱼尾、白文方印、竖排引文 · double frame, column rules, fish-tail, intaglio seal, vertical quotation |

所有字体均为 SIL Open Font License。图像由 [`scripts/render_visuals.py`](../scripts/render_visuals.py) 生成。

All fonts are under the SIL Open Font License. Images are rendered by [`scripts/render_visuals.py`](../scripts/render_visuals.py).

作者肖像由原始照片经代码做墨色单色与网点处理，未使用生成模型重绘。

The author portrait is the original photograph processed in code (ink duotone and halftone); no generative model was used.
