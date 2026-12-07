#!/usr/bin/env python3
"""Render the repository banner and social preview from code (no generative imagery).

Output: assets/banner-light.png, assets/banner-dark.png, assets/social-preview.png
Requires Pillow. Fonts: Noto Serif SC / Noto Sans SC (SIL Open Font License) and a
monospace font. Pass --font-dir if they are not in a standard location.
"""
import argparse
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"

THEMES = {
    "light": dict(paper=(244, 241, 234), ink=(31, 42, 68), muted=(107, 114, 128), rule=(31, 42, 68, 60), red=(217, 71, 43)),
    "dark": dict(paper=(20, 22, 27), ink=(232, 228, 218), muted=(150, 156, 166), rule=(232, 228, 218, 50), red=(235, 96, 66)),
}

FONT_CANDIDATES = {
    "serif": ["NotoSerifSC-VF.ttf", "NotoSerifSC-Regular.otf", "NotoSerifCJK-Regular.ttc"],
    "sans": ["NotoSansSC-VF.ttf", "NotoSansSC-Regular.otf", "NotoSansCJK-Regular.ttc"],
    "mono": ["JetBrainsMono-Regular.ttf", "DejaVuSansMono.ttf", "consola.ttf"],
}
FONT_DIRS = [Path("C:/Windows/Fonts"), Path.home() / "AppData/Local/Microsoft/Windows/Fonts",
             Path("/usr/share/fonts"), Path("/System/Library/Fonts"), Path.home() / "Library/Fonts"]


def find_font(kind, extra_dir=None):
    dirs = ([Path(extra_dir)] if extra_dir else []) + FONT_DIRS
    for name in FONT_CANDIDATES[kind]:
        for d in dirs:
            hits = list(d.rglob(name)) if d.exists() else []
            if hits:
                return str(hits[0])
    raise SystemExit(f"font not found for {kind}: {FONT_CANDIDATES[kind]}")


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight:
        try:
            f.set_variation_by_name(weight)
        except (OSError, ValueError):
            pass
    return f


def paper_texture(size, base, seed=7, strength=10):
    rnd = random.Random(seed)
    w, h = size
    noise = Image.new("L", (w // 2, h // 2))
    noise.putdata([128 + int(rnd.gauss(0, strength)) for _ in range(noise.width * noise.height)])
    noise = noise.resize(size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(0.6))
    img = Image.new("RGB", size, base)
    shade = Image.merge("RGB", [noise] * 3)
    return Image.blend(img, shade, 0.06)


def stamp(draw, center, radius, color, fonts):
    x, y = center
    for r, wdt in ((radius, 4), (radius - 9, 2)):
        draw.ellipse([x - r, y - r, x + r, y + r], outline=color, width=wdt)
    draw.text((x, y - 10), "可证伪", font=fonts["stamp"], fill=color, anchor="mm")
    draw.text((x, y + 24), "FALSIFIABLE", font=fonts["stamp_small"], fill=color, anchor="mm")


def render(theme, size, path, fonts_paths, social=False):
    c = THEMES[theme]
    w, h = size
    s = h / 640 if social else h / 400
    img = paper_texture(size, c["paper"])
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    F = {
        "title": font(fonts_paths["serif"], int(118 * s), "Black"),
        "sub": font(fonts_paths["serif"], int(40 * s), "SemiBold"),
        "body": font(fonts_paths["sans"], int(21 * s), "Regular"),
        "mono": font(fonts_paths["mono"], int(19 * s)),
        "mono_small": font(fonts_paths["mono"], int(16 * s)),
        "stamp": font(fonts_paths["serif"], int(30 * s), "Black"),
        "stamp_small": font(fonts_paths["mono"], int(13 * s)),
    }
    m = int(64 * s)
    # Header: archive number and rule
    d.text((m, int(42 * s)), "AS-2026 / FILE 001", font=F["mono"], fill=c["muted"])
    d.text((w - m, int(42 * s)), "github.com/strongqiang100/ai-sociology", font=F["mono_small"], fill=c["muted"], anchor="ra")
    d.line([(m, int(78 * s)), (w - m, int(78 * s))], fill=c["rule"], width=max(1, int(2 * s)))
    # Title block
    ty = int(108 * s) if social else int(96 * s)
    d.text((m - int(6 * s), ty), "AI社会学", font=F["title"], fill=c["ink"])
    sy = ty + int(150 * s)
    d.text((m, sy), "看 AI 的变化，找人的位置", font=F["sub"], fill=c["ink"])
    if social:
        d.text((m, sy + int(70 * s)), "当生成几乎免费，人的时间、工作、关系和尊严怎样被重新定价？",
               font=F["body"], fill=c["muted"])
    # Footnote-style network using real identifiers
    nodes = [("P01", "时间预算"), ("V009", "注意预算"), ("D003", "卸载与自由时间"), ("M05", "需求弹性")]
    nx = int(w * (0.60 if social else 0.58))
    ny0 = int((200 if social else 120) * s)
    step = int((62 if social else 50) * s)
    pts = [(nx + (i % 2) * int(150 * s), ny0 + i * step) for i in range(len(nodes))]
    for a, b in zip(pts, pts[1:]):
        d.line([a, b], fill=c["rule"], width=max(1, int(2 * s)))
    for (code, label), (x, y) in zip(nodes, pts):
        r = int(6 * s)
        d.ellipse([x - r, y - r, x + r, y + r], fill=c["ink"])
        cx = x + int(18 * s)
        d.text((cx, y), code, font=F["mono"], fill=c["ink"], anchor="lm")
        cw = d.textlength(code, font=F["mono"])
        d.text((cx + cw + int(12 * s), y), label, font=F["body"], fill=c["muted"], anchor="lm")
    # Stamp
    if social:
        stamp(d, (w - m - int(90 * s), int(470 * s)), int(70 * s), c["red"] + (230,), F)
    else:
        stamp(d, (w - m - int(80 * s), int(250 * s)), int(62 * s), c["red"] + (230,), F)
    # Footer rule and counts
    fy = h - int(70 * s)
    d.line([(m, fy), (w - m, fy)], fill=c["rule"], width=max(1, int(2 * s)))
    d.text((m, fy + int(20 * s)), "16 原则 · 128 变量 · 64 推演 · 8 模型 · 2026 证据追踪",
           font=F["body"], fill=c["muted"])
    img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")
    img.save(path, optimize=True)
    print("wrote", path.relative_to(ROOT))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--font-dir")
    a = ap.parse_args()
    fonts_paths = {k: find_font(k, a.font_dir) for k in FONT_CANDIDATES}
    OUT.mkdir(exist_ok=True)
    render("light", (1280, 400), OUT / "banner-light.png", fonts_paths)
    render("dark", (1280, 400), OUT / "banner-dark.png", fonts_paths)
    render("light", (1280, 640), OUT / "social-preview.png", fonts_paths, social=True)


if __name__ == "__main__":
    main()
