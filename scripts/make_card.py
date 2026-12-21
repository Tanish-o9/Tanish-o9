#!/usr/bin/env python3
"""Generate neofetch-style profile cards (card-dark.svg / card-light.svg).

Usage:
    python scripts/make_card.py
    python scripts/make_card.py --photo path/to/photo.jpg
"""
import argparse
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COLS, ROWS = 66, 34
RAMP = " .:-=+*#%@"
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"

DEFAULT_ASCII = [
    "",
    "                 ..::::::::::::::::::::::..                 ",
    "             ..::::::::::::::::::::::::::::::..             ",
    "           .::::::::::::::::::::::::::::::::::::.           ",
    "         .:::::::::----------------------:::::::::.         ",
    "       .:::::::------------------------------:::::::.       ",
    "      .::::::----------------------------------::::::.      ",
    "     .:::::------##########################------:::::.     ",
    "    .:::::-------##########################-------:::::.    ",
    "    .::::--------##########======##########--------::::.    ",
    "   .::::---------###     ##      ##     ###---------::::.   ",
    "   .::::-----------------##      ##-----------------::::.   ",
    "   .::::-----------------##      ##-----------------::::.   ",
    "   .::::-----------------##      ##-----------------::::.   ",
    "   .::::-----------------##      ##-----------------::::.   ",
    "   .::::-----------------##      ##-----------------::::.   ",
    "   .::::-----------------##      ##-----------------::::.   ",
    "   .::::-----------------##      ##-----------------::::.   ",
    "    .::::----------------##########----------------::::.    ",
    "    .:::::----------------------------------------:::::.    ",
    "     .:::::------==========================------:::::.     ",
    "      .::::::----   TANISH KUMAR (@Tanish-o9)  --::::::.    ",
    "       .:::::::--   AI/ML & LLM Systems Eng   -:::::::.     ",
    "         .:::::::::----------------------:::::::::.         ",
    "           .::::::::::::::::::::::::::::::::::::.           ",
    "             ..::::::::::::::::::::::::::::::..             ",
    "                 ..::::::::::::::::::::::..                 ",
    "",
]


def ascii_from_photo(photo_path: Path) -> list[str]:
    """Convert a portrait image into an ASCII art block."""
    from PIL import Image, ImageOps

    im = Image.open(photo_path).convert("L")
    w, h = im.size
    im = im.crop((int(w * 0.08), int(h * 0.05), int(w * 0.92), int(h * 0.62)))
    im = ImageOps.equalize(im)
    im = im.resize((COLS, ROWS), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=3)
    px = im.load()
    lines = []
    for y in range(ROWS):
        row = ""
        for x in range(COLS):
            v = px[x, y] / 255
            v = min(1.0, max(0.0, (v - 0.12) / 0.88)) ** 0.8
            d = 1 - v
            row += RAMP[min(int(d ** 1.1 * (len(RAMP) - 1)), len(RAMP) - 1)]
        lines.append(row.rstrip())
    return lines


W = 62  # panel width in chars


def kv(key: str, val: str) -> tuple[str, ...]:
    dots = max(2, W - len(key) - len(val) - 3)
    return ("kv", key, "." * dots, val)


def head(title: str) -> tuple[str, ...]:
    return ("head", title, "-" * max(2, W - len(title) - 2))


INFO = [
    head("tanish@kumar "),
    kv("Role:", "AI/ML & Backend Engineer"),
    kv("Focus:", "LLM Systems, Inference & RAG"),
    kv("Community:", "Cloud Computing Cell (CCC)"),
    kv("Campus:", "AKGEC, Ghaziabad, India"),
    kv("Education:", "B.Tech CSE (8.50 CGPA)"),
    ("blank",),
    kv("Lang.Programming:", "Python, C, C++, JS, TS"),
    kv("Focus.LLM:", "vLLM, PagedAttention, LoRA, INT8/4"),
    kv("Focus.Agentic:", "LangGraph, LangChain, CrewAI, MCP"),
    kv("Focus.ML:", "PyTorch, Transformers, Distillation"),
    kv("Focus.Backend:", "FastAPI, Django, PostgreSQL, Redis"),
    kv("Focus.Cloud:", "Docker, AWS (EC2/S3), GH Actions"),
    ("blank",),
    head("- Contact "),
    kv("Email:", "tanishrajput673@gmail.com"),
    kv("LinkedIn:", "tanish-kumar-61553b385"),
    kv("GitHub:", "Tanish-o9"),
    kv("LeetCode:", "Tanish_Kumar_123"),
    ("blank",),
    head("- Stats "),
    kv("LeetCode:", "180+ solved (100+ Medium)"),
    kv("Hackathons:", "LNMIIT Finalist, SIH"),
    kv("Status:", "Open to AI/ML & Backend Internships"),
]

THEMES = {
    "dark": dict(
        bg="#0d1117",
        border="#30363d",
        art="#cfa355",
        key="#cfa355",
        val="#e6edf3",
        dots="#484f58",
        head="#e6edf3",
    ),
    "light": dict(
        bg="#ffffff",
        border="#d0d7de",
        art="#8a5a00",
        key="#9a6700",
        val="#1f2328",
        dots="#afb8c1",
        head="#1f2328",
    ),
}


def build(name: str, art: list[str]) -> str:
    """Render an SVG card for the given theme name."""
    t = THEMES[name]
    fs, lh = 8, 10.5
    ifs, ilh = 12, 17
    cw_art, cw_info = fs * 0.6, ifs * 0.6
    pad = 24
    art_w = COLS * cw_art
    info_x = pad + art_w + 28
    width = int(info_x + W * cw_info + pad)
    height = int(max(len(art) * lh, len(INFO) * ilh) + pad * 2 + 8)

    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="Tanish Kumar, neofetch-style profile card">',
        f"<style>text{{font-family:{FONT};white-space:pre}}"
        f'.a{{font-size:{fs}px;fill:{t["art"]}}}.i{{font-size:{ifs}px}}'
        f'.k{{fill:{t["key"]}}}.v{{fill:{t["val"]}}}.d{{fill:{t["dots"]}}}.h{{fill:{t["head"]};font-weight:700}}'
        f".c{{animation:b 1.2s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}</style>",
        f'<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="8" fill="{t["bg"]}" stroke="{t["border"]}"/>',
    ]

    y0 = pad + (height - pad * 2 - len(art) * lh) / 2 + lh
    o.append('<g class="a" xml:space="preserve">')
    for i, line in enumerate(art):
        if line.strip():
            o.append(f'<text class="a" x="{pad}" y="{y0 + i*lh:.1f}">{escape(line)}</text>')
    o.append("</g>")

    y = pad + (height - pad * 2 - len(INFO) * ilh) / 2 + ilh - 3
    for row in INFO:
        if row[0] == "head":
            o.append(
                f'<text class="i h" x="{info_x}" y="{y}">{escape(row[1])}'
                f'<tspan class="d" font-weight="400">{row[2]}</tspan></text>'
            )
        elif row[0] == "kv":
            o.append(
                f'<text class="i" x="{info_x}" y="{y}"><tspan class="d">. </tspan>'
                f'<tspan class="k">{escape(row[1])}</tspan> <tspan class="d">{row[2]}</tspan> '
                f'<tspan class="v">{escape(row[3])}</tspan></text>'
            )
        y += ilh
    o.append(f'<text class="i c" x="{info_x}" y="{y}" fill="{t["key"]}">&#9608;</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate neofetch-style profile cards.")
    parser.add_argument("--photo", type=Path, default=None, help="Optional path to a portrait image")
    args = parser.parse_args()

    art_lines = ascii_from_photo(args.photo) if args.photo and args.photo.exists() else DEFAULT_ASCII
    for theme_name in THEMES:
        out_path = ROOT / f"card-{theme_name}.svg"
        out_path.write_text(build(theme_name, art_lines), encoding="utf-8")
        print(f"wrote {out_path.name}")
