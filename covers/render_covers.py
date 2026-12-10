#!/usr/bin/env python3
"""Render Gay World News episode covers (3000x3000) from covers/episodes.json.

Same v4 system as the local builder in workspace/podcasts/cover-assets/
(build_episode_covers.py): blue #1800ad, lime #d0f70f, masthead
"RAWR. MAGAZIN", badge pill, Archivo Black headline (auto-fit 2400px),
hint line, white show name, footer "rawr.dating". No burst, no arrow,
no "PODCAST" label.

Run by the GitHub Action (.github/workflows/render-covers.yml) whenever
covers/** changes, so episode PNGs are built in the repo without a
browser upload. Fonts are downloaded by the workflow into covers/fonts/.

Usage:
  python3 covers/render_covers.py [--episodes covers/episodes.json]
                                  [--fonts covers/fonts] [--out .]
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 3000, 3000
BLUE = (24, 0, 173)
LIME = (208, 247, 15)
WHITE = (255, 255, 255)
MUTED = (166, 166, 176)


def font(path, size):
    f = ImageFont.truetype(str(path), size)
    try:
        f.set_variation_by_axes([700])  # JetBrains Mono variable -> Bold
    except Exception:
        pass
    return f


def tw(d, text, f):
    return d.textbbox((0, 0), text, font=f)[2]


def th(d, text, f):
    b = d.textbbox((0, 0), text, font=f)
    return b[3] - b[1]


def centered(d, cx, y, text, f, fill):
    d.text((cx - tw(d, text, f) // 2, y), text, font=f, fill=fill)


def fit_font(d, lines, max_w, start, min_size, path):
    size = start
    f = font(path, size)
    while max(tw(d, ln, f) for ln in lines) > max_w and size > min_size:
        size -= 5
        f = font(path, size)
    return f, size


def build(ep, fonts_dir, out_dir):
    archivo = fonts_dir / "ArchivoBlack.ttf"
    mono = fonts_dir / "JetBrainsMono-Variable.ttf"
    img = Image.new("RGB", (W, H), BLUE)
    d = ImageDraw.Draw(img)
    cx = W // 2

    mf = font(mono, 95)
    centered(d, cx, 290, "RAWR. MAGAZIN", mf, LIME)

    bf = font(mono, 100)
    bw = tw(d, ep["badge"], bf)
    bh = th(d, ep["badge"], bf)
    pad_x, pad_y = 85, 40
    y0 = 480
    x0, x1 = cx - bw // 2 - pad_x, cx + bw // 2 + pad_x
    y1 = y0 + bh + 2 * pad_y
    d.rounded_rectangle([x0, y0, x1, y1], radius=(y1 - y0) // 2, outline=WHITE, width=5)
    centered(d, cx, y0 + pad_y - 6, ep["badge"], bf, WHITE)

    hf, hs = fit_font(d, ep["headline"], 2400, 400, 220, archivo)
    hlh = int(hs * 1.02)
    sf, ss = fit_font(d, ep["show"], 2400, 230, 140, archivo)
    slh = int(ss * 1.06)
    hintf = font(mono, 82)
    while tw(d, ep["hint"], hintf) > 2400 and hintf.size > 50:
        hintf = font(mono, hintf.size - 2)

    y = 850
    for ln in ep["headline"]:
        centered(d, cx, y, ln, hf, LIME)
        y += hlh
    y += 80
    centered(d, cx, y, ep["hint"], hintf, WHITE)
    y += 190
    for ln in ep["show"]:
        centered(d, cx, y, ln, sf, WHITE)
        y += slh

    uf = font(mono, 64)
    centered(d, cx, 2740, "rawr.dating", uf, MUTED)

    out = out_dir / ep["file"]
    img.save(out, "PNG")
    print(out.name, img.size, "headline", hs, "show", ss)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--episodes", default="covers/episodes.json")
    ap.add_argument("--fonts", default="covers/fonts")
    ap.add_argument("--out", default=".")
    args = ap.parse_args()
    episodes = json.loads(Path(args.episodes).read_text(encoding="utf-8"))
    for ep in episodes:
        build(ep, Path(args.fonts), Path(args.out))
