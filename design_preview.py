"""Isolated design laboratory. No database or production CSS injection."""
from pathlib import Path
from html import escape
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent / "design-system"
VARIANTS = [
    ("forest", "Forest green"), ("white", "Soft white"), ("gray", "Slate gray"),
    ("evergreen", "Evergreen"), ("teal", "Teal"), ("olive", "Olive"),
    ("sand", "Sand"), ("terracotta", "Terracotta"), ("bordeaux", "Bordeaux"), ("navy", "Navy"),
]
ICON = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11v3h4l12 5V6L7 11H3zM7 14l2 5h3l-2-4"/></svg>'

def tile(classes, title, detail):
    return f'<article class="card card--with-heading {escape(classes)}"><h3 class="card__heading">{ICON}{escape(title)}</h3><p>{escape(detail)}</p></article>'

def render_design():
    tokens = (ROOT / "design-tokens.css").read_text(encoding="utf-8")
    css = (ROOT / "components.css").read_text(encoding="utf-8")
    solid = "".join(tile("card--" + key, name, "Solid · Kampanjer") for key, name in VARIANTS)
    glass = "".join(tile("card--tinted-glass card--" + key + "-glass", name, "Glass · Kampanjer") for key, name in VARIANTS)
    glass += tile("card--glass", "Glass", "Original neutral") + tile("card--glass-neutral", "Neutral glass", "Alternativ neutral")
    html = f"""<!doctype html><html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>
    {tokens}
    {css}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; padding: 28px; background: var(--page-forest); color: #fff; font-family: var(--heading-font); }}
    h1 {{ margin: 0 0 8px; font-size: 30px; }}
    h2 {{ margin: 30px 0 14px; font-size: 20px; font-weight: 600; }}
    p {{ margin: 10px 0 0; font-size: 14px; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit,minmax(min(100%,210px),1fr)); gap: 18px; }}
    .card {{ min-height: 120px; }}
    .card__heading {{ color: inherit; }}
    .note {{ color: #d3e2d9; }}
    </style></head><body><h1>Design</h1><p class="note">ATM · Testyta för färger, kort och rubriker. Endast exempeldata.</p>
    <h2>Solida kort</h2><section class="grid">{solid}</section>
    <h2>Glass-varianter</h2><section class="grid">{glass}</section>
    <h2>Rubrikregler</h2><p class="note">Inter 18 px · vikt 600 · ikon 13 px · mellanrum 7 px · överkant 16 px · vänsterkant 18 px.</p>
    </body></html>"""
    components.html(html, height=1250, scrolling=True)
