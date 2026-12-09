#!/usr/bin/env python3
"""Render every repository visual in the "Ink & Seal" language (see assets/DESIGN.md).

Outputs
  assets/hero-{zh,en}-{light,dark}.jpg      README banners
  assets/social-preview-{zh,en}.png         GitHub social preview
  assets/sections/{zh,en}-NN-{light,dark}.png  section headers
  assets/author-{light,dark}.jpg            author plate (needs --portrait)
  cards/img/{zh,en}/NN.jpg                  judgment cards
  cards/README.md, cards/README.en.md       card pages generated from cards/cards.json

Requires Pillow. Fonts (all SIL OFL): Noto Serif SC, Noto Sans SC, EB Garamond (+Italic),
JetBrains Mono. Use --font-dir to point at a folder that contains them.
"""
import argparse
import json
import math
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "assets"

THEME = {
    "light": dict(paper=(243, 238, 227), ink=(28, 38, 56), muted=(119, 112, 106), rule=(28, 38, 56), seal=(184, 58, 36), faint=(28, 38, 56, 38)),
    "dark": dict(paper=(18, 20, 23), ink=(232, 225, 211), muted=(150, 145, 136), rule=(232, 225, 211), seal=(212, 86, 61), faint=(232, 225, 211, 36)),
}
FONT_FILES = {
    "serif": ["NotoSerifSC-VF.ttf", "NotoSerifSC-Regular.otf"],
    "sans": ["NotoSansSC-VF.ttf", "NotoSansSC-Regular.otf"],
    "garamond": ["EBGaramond-VF.ttf", "EBGaramond[wght].ttf"],
    "garamond_i": ["EBGaramond-Italic-VF.ttf", "EBGaramond-Italic[wght].ttf"],
    "mono": ["JetBrainsMono-VF.ttf", "JetBrainsMono[wght].ttf"],
}
SEARCH = [Path("C:/Windows/Fonts"), Path.home() / "AppData/Local/Microsoft/Windows/Fonts", Path("/usr/share/fonts"),
          Path.home() / ".fonts", Path("/Library/Fonts"), Path.home() / "Library/Fonts"]
FP = {}


def locate_fonts(extra):
    dirs = ([Path(extra)] if extra else []) + SEARCH
    for key, names in FONT_FILES.items():
        for d in dirs:
            if not d.exists():
                continue
            hit = next((p for n in names for p in d.rglob(n)), None)
            if hit:
                FP[key] = str(hit)
                break
        if key not in FP:
            raise SystemExit(f"missing font {names}; pass --font-dir")


def F(kind, size, weight=None):
    f = ImageFont.truetype(FP[kind], int(size))
    if weight:
        try:
            f.set_variation_by_name(weight)
        except (OSError, ValueError):
            pass
    return f


def save_img(img, out):
    out = Path(out)
    img = img.convert("RGB")
    if out.suffix == ".jpg":
        img.save(out, quality=90, optimize=True, progressive=True, subsampling=0)
    else:
        img.save(out, optimize=True)


# ---------------------------------------------------------------- materials
def paper(size, theme, seed=11):
    c = THEME[theme]
    w, h = size
    rnd = random.Random(seed)
    base = Image.new("RGB", size, c["paper"])
    noise = Image.effect_noise((w // 2, h // 2), 18).resize(size, Image.BICUBIC)
    fibres = Image.new("L", size, 0)
    d = ImageDraw.Draw(fibres)
    for _ in range(int(w * h / 2600)):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        ang, ln = rnd.uniform(0, math.pi), rnd.uniform(6, 26)
        d.line([(x, y), (x + ln * math.cos(ang), y + ln * math.sin(ang))], fill=rnd.randint(20, 60), width=1)
    fibres = fibres.filter(ImageFilter.GaussianBlur(0.4))
    tone = ImageChops.add(ImageOps.autocontrast(noise), fibres, scale=1.0)
    tint = (0, 0, 0) if theme == "light" else (255, 255, 255)
    layer = Image.new("RGB", size, tint)
    mask = tone.point(lambda v: int(v * (0.055 if theme == "light" else 0.04)))
    return Image.composite(layer, base, mask)


def frame(d, box, c, outer=3, inner=1, gap=7):
    x0, y0, x1, y1 = box
    d.rectangle([x0, y0, x1, y1], outline=c["rule"], width=outer)
    d.rectangle([x0 + gap, y0 + gap, x1 - gap, y1 - gap], outline=c["rule"], width=inner)


def fishtail(d, x, y, w, h, color):
    """Classical block-print 'fish-tail' mark (鱼尾), pointing down."""
    d.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x, y + h * 0.58), (x - w / 2, y + h)], fill=color)


def seal(size, text, color, seed=3):
    """Intaglio (白文) square seal: red ground, characters carved out, worn edges."""
    s = size
    rnd = random.Random(seed)
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ground = Image.new("L", (s, s), 0)
    gd = ImageDraw.Draw(ground)
    pad = s * 0.04
    gd.rounded_rectangle([pad, pad, s - pad, s - pad], radius=s * 0.05, fill=255)
    carve = Image.new("L", (s, s), 0)
    cd = ImageDraw.Draw(carve)
    chars = list(text)
    f = F("serif", s * 0.34, "Black")
    cell = (s - 2 * pad) / 2
    # Traditional reading order: right column top-to-bottom, then left column.
    order = [(1, 0), (1, 1), (0, 0), (0, 1)]
    for ch, (col, row) in zip(chars, order):
        cx = pad + cell * col + cell / 2
        cy = pad + cell * row + cell / 2
        cd.text((cx, cy + s * 0.01), ch, font=f, fill=255, anchor="mm")
    inner = Image.new("L", (s, s), 0)
    ImageDraw.Draw(inner).rectangle([pad + s * 0.06, pad + s * 0.06, s - pad - s * 0.06, s - pad - s * 0.06], outline=255, width=max(2, int(s * 0.018)))
    carve = ImageChops.lighter(carve, inner)
    mask = ImageChops.subtract(ground, carve)
    wear = Image.effect_noise((s, s), 60).point(lambda v: 0 if v > 238 else 255)
    mask = ImageChops.multiply(mask, wear)
    edge = Image.new("L", (s, s), 0)
    ed = ImageDraw.Draw(edge)
    for _ in range(int(s * 0.5)):
        side = rnd.randint(0, 3)
        t = rnd.uniform(pad, s - pad)
        r = rnd.uniform(0.5, 1.8)
        x, y = [(t, pad), (s - pad, t), (t, s - pad), (pad, t)][side]
        ed.ellipse([x - r, y - r, x + r, y + r], fill=255)
    mask = ImageChops.subtract(mask, edge).filter(ImageFilter.GaussianBlur(0.35))
    img.paste(Image.new("RGBA", (s, s), color + (235,)), (0, 0), mask)
    return img


# ---------------------------------------------------------------- text
NO_START = set("，。、；：！？）》」』”’·…—")
NO_END = set("（《「『“‘")


def wrap_cjk(text, font, width, draw):
    """Wrap CJK text by character, keeping Latin words and numbers whole and honouring kinsoku."""
    import re
    tokens = re.findall(r"[A-Za-z0-9][A-Za-z0-9.%\-–']*|\s|.", text)
    lines, cur = [], ""
    for tok in tokens:
        trial = cur + tok
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
            continue
        if tok in NO_START:
            lines.append(cur[:-1])
            cur = cur[-1] + tok
        elif cur[-1] in NO_END:
            lines.append(cur[:-1])
            cur = cur[-1] + tok
        else:
            lines.append(cur.rstrip())
            cur = tok.lstrip()
    if cur:
        lines.append(cur)
    return lines


def wrap_en(text, font, width, draw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def wrap(text, font, width, draw, lang):
    return wrap_cjk(text, font, width, draw) if lang == "zh" else wrap_en(text, font, width, draw)


def spaced(d, xy, text, font, fill, tracking, anchor_right=False):
    x, y = xy
    widths = [d.textlength(ch, font=font) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    if anchor_right:
        x -= total
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=font, fill=fill)
        x += w + tracking
    return total


def vertical(d, x, y, text, font, fill, step):
    for i, ch in enumerate(text):
        d.text((x, y + i * step), ch, font=font, fill=fill, anchor="mm")


# ---------------------------------------------------------------- hero
HERO = {
    "zh": dict(sub="看 AI 的变化，找人的位置", line="当生成几乎免费，人的时间、工作、关系与尊严，怎样被重新定价？",
               foot="十六原则　一百二十八变量　六十四推演　八模型　二〇二六证据追踪", file="卷宗 AS-2026 · 第一号"),
    "en": dict(sub="Watch how AI changes. Find where people stand.",
               line="When generation becomes almost free, how are time, work, relationships and dignity repriced?",
               foot="16 principles · 128 variables · 64 derivations · 8 models · 2026 evidence tracker", file="FILE AS-2026 · NO. 001"),
}


def render_hero(lang, theme, size=(1280, 560), out=None, social=False):
    c = THEME[theme]
    w, h = size
    img = paper(size, theme)
    d = ImageDraw.Draw(img, "RGBA")
    m = 36
    frame(d, (m, m, w - m, h - m), c)
    t = HERO[lang]
    # vertical classical column on the right, between column rules
    colw = 150
    cx1 = w - m - 7 - colw
    d.line([(cx1, m + 7), (cx1, h - m - 7)], fill=c["rule"], width=1)
    vf = F("serif", 30, "SemiBold")
    step = 42
    top = m + 82
    vertical(d, cx1 + colw * 0.66, top, "吾生也有涯", vf, c["ink"], step)
    vertical(d, cx1 + colw * 0.34, top, "而知也无涯", vf, c["ink"], step)
    fishtail(d, cx1 + colw / 2, m + 24, 26, 22, c["ink"])
    sf = F("serif", 15, "Regular")
    d.text((cx1 + colw * 0.5, top + step * 5 + 4), "《庄子》", font=sf, fill=c["muted"], anchor="mm")
    sz = 92
    s_img = seal(sz, "人的位置", c["seal"])
    img.paste(s_img, (int(cx1 + (colw - sz) / 2), int(h - m - 7 - sz - 24)), s_img)
    # left block
    x = m + 56
    if lang == "zh":
        d.text((x, m + 42), t["file"], font=F("sans", 15, "Regular"), fill=c["muted"])
    else:
        spaced(d, (x, m + 42), t["file"], F("mono", 14, "Regular"), c["muted"], 1)
    ttl = F("serif", 150 if social else 138, "Black")
    ty = m + 78
    d.text((x - 8, ty), "AI社会学", font=ttl, fill=c["ink"])
    tb = d.textbbox((x - 8, ty), "AI社会学", font=ttl)
    en_cap = F("garamond", 21, "SemiBold")
    spaced(d, (x + 2, tb[3] + 16), "AI  SOCIOLOGY", en_cap, c["muted"], 7)
    y = tb[3] + 62
    if lang == "zh":
        d.text((x, y), t["sub"], font=F("serif", 40, "SemiBold"), fill=c["ink"])
        y += 66
        d.text((x, y), t["line"], font=F("sans", 20, "Regular"), fill=c["muted"])
    else:
        d.text((x, y), t["sub"], font=F("garamond", 40, "Medium"), fill=c["ink"])
        y += 60
        for ln in wrap_en(t["line"], F("garamond_i", 23, "Italic"), cx1 - x - 60, d):
            d.text((x, y), ln, font=F("garamond_i", 23, "Italic"), fill=c["muted"])
            y += 30
    fy = h - m - 62
    d.line([(x, fy), (cx1 - 40, fy)], fill=c["faint"], width=1)
    ff = F("sans", 16, "Regular") if lang == "zh" else F("garamond", 19, "Regular")
    d.text((x, fy + 16), t["foot"], font=ff, fill=c["muted"])
    save_img(img, out)


# ---------------------------------------------------------------- section headers
SECTIONS = [
    ("壹", "I", "十个判断", "Ten Judgments"),
    ("贰", "II", "趋势与证据", "Trends and Evidence"),
    ("叁", "III", "古今对读", "Ancient and Modern"),
    ("肆", "IV", "三分钟上手", "Get Started"),
    ("伍", "V", "专家与技能", "Experts and Skills"),
    ("陆", "VI", "理论地图", "The Theory"),
    ("柒", "VII", "关于作者", "About the Author"),
    ("捌", "VIII", "参与", "Contribute"),
]


def render_section(i, lang, theme, out):
    c = THEME[theme]
    w, h = 1280, 150
    img = paper((w, h), theme, seed=40 + i)
    d = ImageDraw.Draw(img, "RGBA")
    num_zh, num_en, ttl_zh, ttl_en = SECTIONS[i]
    d.line([(8, 22), (w - 8, 22)], fill=c["rule"], width=2)
    d.line([(8, 28), (w - 8, 28)], fill=c["rule"], width=1)
    d.line([(8, h - 18), (w - 8, h - 18)], fill=c["faint"], width=1)
    fishtail(d, 40, 40, 22, 20, c["seal"])
    if lang == "zh":
        d.text((76, 80), num_zh, font=F("serif", 64, "Light"), fill=c["ink"], anchor="lm")
        d.text((170, 74), ttl_zh, font=F("serif", 46, "Bold"), fill=c["ink"], anchor="lm")
        tw = d.textlength(ttl_zh, font=F("serif", 46, "Bold"))
        spaced(d, (170 + tw + 28, 64), ttl_en.upper(), F("garamond", 17, "SemiBold"), c["muted"], 4)
    else:
        d.text((76, 80), num_en, font=F("garamond", 66, "Regular"), fill=c["ink"], anchor="lm")
        nx = 76 + d.textlength(num_en, font=F("garamond", 66, "Regular")) + 34
        d.text((nx, 76), ttl_en, font=F("garamond", 50, "SemiBold"), fill=c["ink"], anchor="lm")
        tw = d.textlength(ttl_en, font=F("garamond", 50, "SemiBold"))
        d.text((nx + tw + 24, 80), ttl_zh, font=F("serif", 22, "Regular"), fill=c["muted"], anchor="lm")
    spaced(d, (w - 40, 100), f"AI SOCIOLOGY · {num_en}", F("mono", 13, "Regular"), c["muted"], 2, anchor_right=True)
    save_img(img, out)


# ---------------------------------------------------------------- author plate
def render_author(src, theme, out):
    c = THEME[theme]
    W, H = 720, 900
    img = paper((W, H), theme, seed=77)
    d = ImageDraw.Draw(img, "RGBA")
    frame(d, (24, 24, W - 24, H - 24), c)
    photo = Image.open(src).convert("L")
    pw, ph = photo.size
    crop = photo.crop((int(pw * 0.14), int(ph * 0.03), int(pw * 0.86), int(ph * 0.93)))  # 4:5 head and shoulders
    pbox = (70, 70, W - 70, H - 170)
    bw, bh = pbox[2] - pbox[0], pbox[3] - pbox[1]
    crop = ImageOps.fit(crop, (bw, bh), Image.LANCZOS, centering=(0.5, 0.35))
    crop = ImageOps.autocontrast(crop, cutoff=(0.5, 0.3))
    crop = crop.point(lambda v: int(255 * (v / 255) ** 0.9))
    crop = crop.filter(ImageFilter.UnsharpMask(radius=1.6, percent=45, threshold=3))
    # Continuous 45-degree halftone screen, supersampled, for a printed-plate feel.
    import numpy as np
    ss = 3
    big = crop.filter(ImageFilter.GaussianBlur(0.8)).resize((bw * ss, bh * ss), Image.LANCZOS)
    t = np.asarray(big, dtype=np.float32) / 255.0
    yy, xx = np.mgrid[0:t.shape[0], 0:t.shape[1]].astype(np.float32)
    period = 3.0 * ss
    u = (xx + yy) * (math.pi / period) / math.sqrt(2)
    v = (xx - yy) * (math.pi / period) / math.sqrt(2)
    screen = (np.cos(u) * np.cos(v)) * 0.5 + 0.5
    ink_amt = np.clip((screen - t) * 6.0 + 0.5, 0, 1)
    dots = Image.fromarray(((1 - ink_amt) * 255).astype(np.uint8)).resize((bw, bh), Image.LANCZOS)
    tone = Image.blend(crop, dots, 0.2)
    # Duotone: ink to paper; fade the edges into the sheet.
    ink, pap = (28, 38, 56), (243, 238, 227)
    duo = ImageOps.colorize(tone, black=ink, white=pap)
    if theme == "dark":
        duo = ImageOps.colorize(tone, black=(14, 16, 19), white=(222, 214, 198))
    fade = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(fade).rectangle([0, 0, bw, bh], fill=255)
    vign = Image.new("L", (bw, bh), 255)
    vd = ImageDraw.Draw(vign)
    for k in range(36):
        vd.rectangle([k, k, bw - 1 - k, bh - 1 - k], outline=int(255 * k / 36))
    img.paste(duo, (pbox[0], pbox[1]), vign.filter(ImageFilter.GaussianBlur(6)))
    d.rectangle(pbox, outline=c["rule"], width=1)
    # caption
    d.text((70, H - 140), "图版 · 作者", font=F("serif", 26, "SemiBold"), fill=c["ink"])
    spaced(d, (70, H - 98), "PLATE  ·  THE AUTHOR", F("garamond", 17, "SemiBold"), c["muted"], 4)
    d.text((70, H - 66), "未来不是一个观点，而是一组变量。", font=F("serif", 17, "Regular"), fill=c["muted"])
    s = seal(78, "人的位置", c["seal"], seed=9)
    img.paste(s, (W - 70 - 78, H - 150), s)
    save_img(img, out)


# ---------------------------------------------------------------- cards
def render_card(card, meta, lang, out):
    c = THEME["light"]
    W, H = 1080, 1350
    img = paper((W, H), "light", seed=100 + int(card["id"]))
    d = ImageDraw.Draw(img, "RGBA")
    m = 44
    frame(d, (m, m, W - m, H - m), c)
    t = card[lang]
    x, right = m + 64, W - m - 64
    width = right - x
    # header
    fishtail(d, x + 12, m + 52, 24, 22, c["seal"])
    head = f"判断 {card['id']}" if lang == "zh" else f"JUDGMENT {card['id']}"
    hf = F("serif", 26, "SemiBold") if lang == "zh" else F("garamond", 24, "SemiBold")
    d.text((x + 40, m + 63), head, font=hf, fill=c["ink"], anchor="lm")
    sec = meta["sections"][card["section"]][lang]
    st = meta["status"][card["status"]][lang]
    rf = F("sans", 19, "Regular") if lang == "zh" else F("garamond", 21, "Regular")
    d.text((right, m + 63), f"{sec} · {st}", font=rf, fill=c["muted"], anchor="rm")
    d.line([(x, m + 104), (right, m + 104)], fill=c["rule"], width=1)
    # title
    if lang == "zh":
        tf, lh, maxw = F("serif", 80, "Black"), 108, width
    else:
        tf, lh, maxw = F("garamond", 76, "SemiBold"), 84, width
    lines = wrap(t["title"], tf, maxw, d, lang)
    while len(lines) > 4:
        tf = F(*(("serif", tf.size - 6, "Black") if lang == "zh" else ("garamond", tf.size - 6, "SemiBold")))
        lh = int(tf.size * (1.36 if lang == "zh" else 1.12))
        lines = wrap(t["title"], tf, maxw, d, lang)
    # faint numeral watermark above the quotation band (mask composite: text alpha is not blended by ImageDraw)
    qy = H - m - 250
    wm = F("garamond", 420, "Regular")
    wmask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(wmask).text((right + 18, qy - 6), card["id"], font=wm, fill=255, anchor="rd")
    img.paste(Image.new("RGB", (W, H), c["ink"]), (0, 0), wmask.point(lambda v: int(v * 0.055)))
    y = m + 150
    for ln in lines:
        d.text((x, y), ln, font=tf, fill=c["ink"])
        y += lh
    y += 34
    # basis
    lab = F("serif", 24, "Bold") if lang == "zh" else F("garamond", 22, "SemiBold")
    bf = F("sans", 28, "Regular") if lang == "zh" else F("garamond", 31, "Regular")
    blh = 48 if lang == "zh" else 40
    for label, body in ((("依据", "BASIS"), t["basis"]), (("边界", "WHEN IT FAILS"), t["boundary"])):
        name = label[0] if lang == "zh" else label[1]
        if lang == "zh":
            d.text((x, y), name, font=lab, fill=c["seal"] if name == "边界" else c["ink"])
        else:
            spaced(d, (x, y + 2), name, F("garamond", 19, "SemiBold"), c["seal"] if name.startswith("WHEN") else c["ink"], 3)
        y += 40
        for ln in wrap(body, bf, width, d, lang):
            d.text((x, y), ln, font=bf, fill=c["ink"] if name in ("依据", "BASIS") else c["muted"])
            y += blh
        y += 26
    # quotation band at the bottom
    d.line([(x, qy), (right, qy)], fill=c["faint"], width=1)
    if lang == "zh":
        qf = F("serif", 34, "SemiBold")
        qlines = wrap_cjk("“" + card["zh"]["quote"] + "”", qf, width - 140, d)
        qlh = 50
    else:
        qf = F("garamond_i", 32, "Italic")
        qlines = wrap_en("\u201c" + card["en"]["quote"] + "\u201d", qf, width - 140, d)
        qlh = 40
    yy = qy + 34
    for ln in qlines[:3]:
        d.text((x, yy), ln, font=qf, fill=c["ink"])
        yy += qlh
    srcf = F("sans", 20, "Regular") if lang == "zh" else F("garamond", 22, "Regular")
    d.text((x, yy + 10), "—— " + t["source"] if lang == "zh" else "— " + t["source"], font=srcf, fill=c["muted"])
    s = seal(104, "人的位置", c["seal"], seed=int(card["id"]))
    img.paste(s, (right - 104, qy + 30), s)
    # footer
    fy = H - m - 52
    d.text((x, fy), card["ids"], font=F("mono", 18, "Regular"), fill=c["muted"])
    d.text((right, fy), "github.com/strongqiang100/ai-sociology", font=F("mono", 16, "Regular"), fill=c["muted"], anchor="ra")
    if y > qy - 10:
        print(f"  warning: card {card['id']} {lang} body overlaps quote band (y={y}, band={qy})")
    save_img(img, out)


STATUS_ICON = {"green": "🟢", "orange": "🟠", "blue": "🔵", "white": "⚪"}


def card_pages(meta):
    cards = meta["cards"]
    for lang in ("zh", "en"):
        other = "README.en.md" if lang == "zh" else "README.md"
        if lang == "zh":
            out = ["# 十六张判断卡", "", f"[English]({other}) · [← 返回首页](../README.md) · [2026 证据追踪](../evidence/2026.md) · [五卷理论](../theory/README.md)", "",
                   "每张卡由四部分组成：**判断**、**依据**、**边界**（不成立的情形），以及一句**古今对读**的引文。", "",
                   "> [!IMPORTANT]", "> 这些是判断，不是定律。转发时请把“边界”一起带上，脱离条件的判断就成了口号。", "",
                   "证据状态：🟢 有研究支持 · 🟠 支持与挑战并存 · 🔵 机制推演 · ⚪ 待检验", ""]
        else:
            out = ["# Sixteen judgment cards", "", f"[中文]({other}) · [← Home](../README.en.md) · [2026 evidence tracker](../evidence/2026.en.md) · [Five volumes](../theory/README.md)", "",
                   "Each card has four parts: a **judgment**, its **basis**, **when it fails**, and a quotation that sets an ancient text beside a modern one.", "",
                   "> [!IMPORTANT]", "> These are judgments, not laws. Share the failure condition with the judgment; without its conditions a judgment becomes a slogan.", "",
                   "Evidence: 🟢 supported by research · 🟠 mixed · 🔵 mechanism · ⚪ untested", ""]
        current = None
        for cd in cards:
            if cd["section"] != current:
                current = cd["section"]
                out += ["---", "", f"## {meta['sections'][current][lang]}", ""]
            t = cd[lang]
            out += [f"### {cd['id']} · {t['title']} {STATUS_ICON[cd['status']]}", "",
                    f"<img src=\"img/{lang}/{cd['id']}.jpg\" alt=\"{t['title']}\" width=\"420\">", ""]
            if lang == "zh":
                out += [f"- **依据**：{t['basis']}", f"- **边界**：{t['boundary']}", f"- **古今对读**：“{t['quote']}”——{t['source']}", f"- **编号**：{cd['ids']}", ""]
            else:
                out += [f"- **Basis**: {t['basis']}", f"- **When it fails**: {t['boundary']}", f"- **Quotation**: \u201c{t['quote']}\u201d — {t['source']}", f"- **IDs**: {cd['ids']}", ""]
        if lang == "zh":
            out += ["---", "", "卡片图片由 [`scripts/render_visuals.py`](../scripts/render_visuals.py) 根据 [`cards.json`](cards.json) 生成，可以自由转发。研究来源与核对状态见 [2026 证据追踪](../evidence/2026.md)。", ""]
        else:
            out += ["---", "", "Card images are rendered by [`scripts/render_visuals.py`](../scripts/render_visuals.py) from [`cards.json`](cards.json) and may be shared freely. Sources and verification status: [2026 evidence tracker](../evidence/2026.en.md).", ""]
        name = "README.md" if lang == "zh" else "README.en.md"
        (ROOT / "cards" / name).write_text("\n".join(out), encoding="utf-8", newline="\n")
        print("wrote cards/" + name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--font-dir")
    ap.add_argument("--portrait", help="path to the original author photo")
    ap.add_argument("--only", choices=["hero", "sections", "author", "cards"])
    a = ap.parse_args()
    locate_fonts(a.font_dir)
    (A / "sections").mkdir(parents=True, exist_ok=True)
    if a.only in (None, "hero"):
        for lang in ("zh", "en"):
            for theme in ("light", "dark"):
                render_hero(lang, theme, out=A / f"hero-{lang}-{theme}.jpg")
            render_hero(lang, "light", size=(1280, 640), out=A / f"social-preview-{lang}.png", social=True)
        print("wrote hero and social preview")
    if a.only in (None, "sections"):
        for i in range(len(SECTIONS)):
            for lang in ("zh", "en"):
                for theme in ("light", "dark"):
                    render_section(i, lang, theme, A / "sections" / f"{lang}-{i + 1:02}-{theme}.jpg")
        print("wrote section headers")
    if a.only in (None, "author") and a.portrait:
        for theme in ("light", "dark"):
            render_author(a.portrait, theme, A / f"author-{theme}.jpg")
        print("wrote author plates")
    if a.only in (None, "cards"):
        meta = json.loads((ROOT / "cards" / "cards.json").read_text(encoding="utf-8"))
        for lang in ("zh", "en"):
            (ROOT / "cards" / "img" / lang).mkdir(parents=True, exist_ok=True)
            for cd in meta["cards"]:
                render_card(cd, meta, lang, ROOT / "cards" / "img" / lang / f"{cd['id']}.jpg")
        card_pages(meta)
        print("wrote cards")


if __name__ == "__main__":
    main()
