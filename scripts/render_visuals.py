#!/usr/bin/env python3
"""Render the repository visuals in a plain, minimal style (see assets/DESIGN.md).

Outputs
  assets/hero-{zh,en}-{light,dark}.jpg   README banners
  assets/social-preview.png              GitHub social preview (bilingual)
  assets/author.jpg                      author photo (needs --portrait)
  cards/img/{zh,en}/NN.jpg               judgment cards
  cards/README.md, cards/README.en.md    card pages generated from cards/cards.json

Requires Pillow. Fonts (SIL OFL): Noto Sans SC, JetBrains Mono. Use --font-dir if needed.
"""
import argparse
import json
import math
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "assets"

THEME = {
    "light": dict(bg=(247, 246, 243), ink=(22, 24, 29), muted=(107, 111, 118), rule=(214, 211, 204)),
    "dark": dict(bg=(17, 18, 21), ink=(236, 234, 229), muted=(150, 153, 160), rule=(52, 54, 60)),
}
FONT_FILES = {"sans": ["NotoSansSC-VF.ttf", "NotoSansSC-Regular.otf"], "mono": ["JetBrainsMono-VF.ttf", "JetBrainsMono[wght].ttf"]}
SEARCH = [Path("C:/Windows/Fonts"), Path.home() / "AppData/Local/Microsoft/Windows/Fonts", Path("/usr/share/fonts"),
          Path.home() / ".fonts", Path("/Library/Fonts"), Path.home() / "Library/Fonts"]
FP = {}


def locate_fonts(extra):
    dirs = ([Path(extra)] if extra else []) + SEARCH
    for key, names in FONT_FILES.items():
        for d in dirs:
            if d.exists():
                hit = next((p for n in names for p in d.rglob(n)), None)
                if hit:
                    FP[key] = str(hit)
                    break
        if key not in FP:
            raise SystemExit(f"missing font {names}; pass --font-dir")


def F(size, weight="Regular", kind="sans"):
    f = ImageFont.truetype(FP[kind], int(size))
    try:
        f.set_variation_by_name(weight)
    except (OSError, ValueError):
        pass
    return f


def save(img, out):
    out = Path(out)
    img = img.convert("RGB")
    if out.suffix == ".jpg":
        img.save(out, quality=90, optimize=True, progressive=True, subsampling=0)
    else:
        img.save(out, optimize=True)


# ---------------------------------------------------------------- text layout
NO_START = set("，。、；：！？）》」』”’…—")
NO_END = set("（《「『“‘")


def wrap(text, font, width, draw):
    """Wrap mixed Chinese/English text: CJK by character, Latin words and numbers kept whole."""
    tokens = re.findall(r"[A-Za-z0-9][A-Za-z0-9.,%\-–'’]*|\s+|.", text)
    lines, cur = [], ""
    for tok in tokens:
        trial = cur + tok
        if draw.textlength(trial, font=font) <= width or not cur.strip():
            cur = trial
            continue
        if tok in NO_START or (tok.strip() and tok[0] in NO_START):
            lines.append(cur[:-1].rstrip())
            cur = cur[-1] + tok
        elif cur[-1] in NO_END:
            lines.append(cur[:-1].rstrip())
            cur = cur[-1] + tok
        else:
            lines.append(cur.rstrip())
            cur = tok.lstrip()
    if cur.strip():
        lines.append(cur.strip())
    return lines


def block(d, x, y, text, font, width, fill, leading):
    for ln in wrap(text, font, width, d):
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- hero
# Every banner is bilingual so the first screen works for both Chinese and English readers.
HERO = {
    "zh": dict(title="AI社会学", alt="AI Sociology", sub="看 AI 的变化，找人的位置",
               alt_sub="Watch how AI changes. Find where people stand.",
               foot="16 项原则 · 128 个变量 · 64 条推演 · 8 个模型 · 16 张判断卡 · 中文 / English"),
    "en": dict(title="AI Sociology", alt="AI社会学", sub="Watch how AI changes. Find where people stand.",
               alt_sub="看 AI 的变化，找人的位置",
               foot="16 principles · 128 variables · 64 derivations · 8 models · 16 judgment cards · English / 中文"),
}


def render_hero(lang, theme, out, size=(1280, 440)):
    c = THEME[theme]
    w, h = size
    img = Image.new("RGB", size, c["bg"])
    d = ImageDraw.Draw(img)
    t = HERO[lang]
    x = 88
    tall = h >= 600
    title_f = F(120 if lang == "zh" else 104, "Bold")
    y = 104 if tall else 62
    d.text((x - 4, y), t["title"], font=title_f, fill=c["ink"])
    tb = d.textbbox((x - 4, y), t["title"], font=title_f)
    alt_f = F(34 if lang == "zh" else 40, "Medium")
    d.text((tb[2] + 28, y + title_f.getmetrics()[0]), t["alt"], font=alt_f, fill=c["muted"], anchor="ls")
    y = tb[3] + 34
    d.text((x, y), t["sub"], font=F(36 if lang == "zh" else 34, "Medium"), fill=c["ink"])
    y += 60
    d.text((x, y), t["alt_sub"], font=F(24 if lang == "zh" else 26), fill=c["muted"])
    fy = h - (96 if tall else 66)
    d.line([(x, fy), (w - x, fy)], fill=c["rule"], width=1)
    d.text((x, fy + 20), t["foot"], font=F(17), fill=c["muted"])
    save(img, out)


# ---------------------------------------------------------------- author photo
def render_author(src, out):
    """Plain black-and-white portrait: crop, gentle tonal curve, soft vignette. No overlays."""
    im = Image.open(src).convert("L")
    w, h = im.size
    im = im.crop((int(w * 0.12), int(h * 0.02), int(w * 0.88), int(h * 0.97)))
    im = ImageOps.fit(im, (720, 900), Image.LANCZOS, centering=(0.5, 0.32))
    im = ImageOps.autocontrast(im, cutoff=(0.4, 0.2))
    curve = [int(255 * (0.5 - 0.5 * math.cos(math.pi * (v / 255) ** 0.95))) for v in range(256)]
    im = Image.blend(im, im.point(curve), 0.45)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=35, threshold=3))
    vign = Image.radial_gradient("L").resize(im.size).point(lambda v: 255 - int(min(255, v * 1.15)) // 4)
    im = Image.composite(im, im.point(lambda v: int(v * 0.82)), vign)
    tone = ImageOps.colorize(im, black=(18, 18, 20), white=(246, 245, 241))
    save(tone, out)


# ---------------------------------------------------------------- cards
def render_card(card, meta, lang, out):
    c = THEME["light"]
    W, H = 1080, 1350
    img = Image.new("RGB", (W, H), c["bg"])
    d = ImageDraw.Draw(img)
    t = card[lang]
    x, right = 96, W - 96
    width = right - x
    zh = lang == "zh"
    # header
    d.text((x, 92), card["id"], font=F(30, "Bold"), fill=c["ink"])
    meta_txt = f"{meta['sections'][card['section']][lang]} · {meta['status'][card['status']][lang]}"
    d.text((right, 98), meta_txt, font=F(21), fill=c["muted"], anchor="ra")
    d.line([(x, 152), (right, 152)], fill=c["rule"], width=2)
    # title
    size = 74 if zh else 70
    tf = F(size, "Bold")
    lines = wrap(t["title"], tf, width, d)
    while len(lines) > 4:
        size -= 6
        tf = F(size, "Bold")
        lines = wrap(t["title"], tf, width, d)
    y = 196
    lead = int(size * (1.4 if zh else 1.22))
    for ln in lines:
        d.text((x, y), ln, font=tf, fill=c["ink"])
        y += lead
    y += 40
    # basis and boundary
    body = F(29 if zh else 30)
    bl = 50 if zh else 44
    labels = (("依据", "边界") if zh else ("Basis", "When it fails"))
    for label, text, color in ((labels[0], t["basis"], c["ink"]), (labels[1], t["boundary"], c["muted"])):
        d.text((x, y), label, font=F(22, "Medium"), fill=c["muted"])
        y += 42
        y = block(d, x, y, text, body, width, color, bl)
        y += 34
    # source and footer
    fy = H - 220
    if y > fy - 10:
        print(f"  warning: card {card['id']} {lang} body reaches footer (y={y})")
    d.line([(x, fy), (right, fy)], fill=c["rule"], width=2)
    d.text((x, fy + 28), "来源" if zh else "Source", font=F(20, "Medium"), fill=c["muted"])
    block(d, x, fy + 62, t["ref"], F(21), width, c["muted"], 32)
    d.text((x, H - 76), card["ids"], font=F(18, "Regular", "mono"), fill=c["muted"])
    d.text((right, H - 76), "github.com/strongqiang100/ai-sociology", font=F(18, "Regular", "mono"), fill=c["muted"], anchor="ra")
    save(img, out)


STATUS_ICON = {"green": "🟢", "orange": "🟠", "blue": "🔵", "white": "⚪"}


def card_pages(meta):
    for lang in ("zh", "en"):
        zh = lang == "zh"
        if zh:
            out = ["# 十六张判断卡", "", "[English](README.en.md) · [返回首页](../README.md) · [2026 证据追踪](../evidence/2026.md) · [五卷理论](../theory/README.md)", "",
                   "每张卡写清楚三件事：判断是什么，依据是什么，什么情况下不成立。图片可以直接转发，转发时请带上“边界”。", "",
                   "证据状态：🟢 有研究支持 · 🟠 证据有分歧 · 🔵 机制推演 · ⚪ 待检验", ""]
        else:
            out = ["# Sixteen judgment cards", "", "[中文](README.md) · [Home](../README.en.md) · [2026 evidence tracker](../evidence/2026.en.md) · [Five volumes](../theory/README.md)", "",
                   "Each card states three things: the judgment, its basis, and when it fails. Images may be shared freely; please keep the failure condition with them.", "",
                   "Evidence: 🟢 supported by research · 🟠 mixed · 🔵 mechanism · ⚪ untested", ""]
        current = None
        for cd in meta["cards"]:
            if cd["section"] != current:
                current = cd["section"]
                out += ["---", "", f"## {meta['sections'][current][lang]}", ""]
            t = cd[lang]
            out += [f"### {cd['id']} · {t['title']} {STATUS_ICON[cd['status']]}", "",
                    f"<img src=\"img/{lang}/{cd['id']}.jpg\" alt=\"{t['title']}\" width=\"420\">", ""]
            if zh:
                out += [f"- **依据**：{t['basis']}", f"- **边界**：{t['boundary']}", f"- **来源**：{t['ref']}", f"- **编号**：{cd['ids']}", ""]
            else:
                out += [f"- **Basis**: {t['basis']}", f"- **When it fails**: {t['boundary']}", f"- **Source**: {t['ref']}", f"- **IDs**: {cd['ids']}", ""]
        if zh:
            out += ["---", "", "卡片由 [`scripts/render_visuals.py`](../scripts/render_visuals.py) 根据 [`cards.json`](cards.json) 生成。研究出处和核对状态见 [2026 证据追踪](../evidence/2026.md)。", ""]
        else:
            out += ["---", "", "Cards are rendered by [`scripts/render_visuals.py`](../scripts/render_visuals.py) from [`cards.json`](cards.json). Sources and verification status: [2026 evidence tracker](../evidence/2026.en.md).", ""]
        (ROOT / "cards" / ("README.md" if zh else "README.en.md")).write_text("\n".join(out), encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--font-dir")
    ap.add_argument("--portrait", help="path to the original author photo")
    ap.add_argument("--only", choices=["hero", "author", "cards"])
    a = ap.parse_args()
    locate_fonts(a.font_dir)
    if a.only in (None, "hero"):
        for lang in ("zh", "en"):
            for theme in ("light", "dark"):
                render_hero(lang, theme, A / f"hero-{lang}-{theme}.jpg")
        # GitHub allows a single social preview, so it is bilingual.
        render_hero("zh", "light", A / "social-preview.png", size=(1280, 640))
        print("wrote hero and social preview")
    if a.only in (None, "author") and a.portrait:
        render_author(a.portrait, A / "author.jpg")
        print("wrote author photo")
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
