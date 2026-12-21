#!/usr/bin/env python3
"""Generate full-width neofetch-style profile cards (card-dark.svg / card-light.svg).

Usage:
    python scripts/make_card.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
W = 96  # panel width in chars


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
    kv("Lang.Core:", "Python, C++, C, TypeScript, JavaScript"),
    kv("LLM.Serving:", "vLLM, PagedAttention, Continuous Batching, KV Cache, INT8/INT4"),
    kv("LLM.Tuning:", "PEFT/LoRA, Knowledge Distillation, Guardrails, Eval, Dedup/PII"),
    kv("Agentic.AI:", "LangGraph, LangChain, CrewAI, Agno, MCP, Tool Calling, AI Memory"),
    kv("ML.Deep:", "PyTorch, Hugging Face Transformers, Scikit-learn, NLP, LSTM/GRU, CV"),
    kv("Backend.API:", "FastAPI, Django, REST APIs, JWT, React, Tailwind CSS, Streamlit"),
    kv("Data.Vector:", "PostgreSQL, Redis, MongoDB, FAISS, ChromaDB, Supabase, Firebase"),
    kv("Cloud.DevOps:", "Docker, AWS (EC2, S3), GitHub Actions, Linux, Vercel, n8n"),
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
        key="#cfa355",
        val="#e6edf3",
        dots="#484f58",
        head="#e6edf3",
    ),
    "light": dict(
        bg="#ffffff",
        border="#d0d7de",
        key="#9a6700",
        val="#1f2328",
        dots="#afb8c1",
        head="#1f2328",
    ),
}


def build(name: str) -> str:
    """Render a full-width SVG card for the given theme name."""
    t = THEMES[name]
    ifs, ilh = 13, 19
    cw_info = ifs * 0.6
    pad = 32
    width = int(W * cw_info + pad * 2)
    height = int(len(INFO) * ilh + pad * 2 + 12)

    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="Tanish Kumar, neofetch-style profile card">',
        f"<style>text{{font-family:{FONT};white-space:pre}}"
        f".i{{font-size:{ifs}px}}"
        f'.k{{fill:{t["key"]}}}.v{{fill:{t["val"]}}}.d{{fill:{t["dots"]}}}.h{{fill:{t["head"]};font-weight:700}}'
        f".c{{animation:b 1.2s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}</style>",
        f'<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="8" fill="{t["bg"]}" stroke="{t["border"]}"/>',
    ]

    y = pad + ilh - 3
    for row in INFO:
        if row[0] == "head":
            o.append(
                f'<text class="i h" x="{pad}" y="{y}">{escape(row[1])}'
                f'<tspan class="d" font-weight="400">{row[2]}</tspan></text>'
            )
        elif row[0] == "kv":
            o.append(
                f'<text class="i" x="{pad}" y="{y}"><tspan class="d">. </tspan>'
                f'<tspan class="k">{escape(row[1])}</tspan> <tspan class="d">{row[2]}</tspan> '
                f'<tspan class="v">{escape(row[3])}</tspan></text>'
            )
        y += ilh
    o.append(f'<text class="i c" x="{pad}" y="{y}" fill="{t["key"]}">&#9608;</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    for theme_name in THEMES:
        out_path = ROOT / f"card-{theme_name}.svg"
        out_path.write_text(build(theme_name), encoding="utf-8")
        print(f"wrote {out_path.name}")
