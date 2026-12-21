"""Shared UI helpers: page shell, sidebar, section headers, small HTML pieces."""

import streamlit as st

from styles import CSS

PAGES = [
    "Overview",
    "Emergency Mode",
    "Guardian Mode",
    "Reporting Mode",
    "Safety & Privacy",
    "Pilot Plan",
]

SHIELD_SVG = """
<svg viewBox="0 0 24 24" width="46" height="46" fill="none" stroke-width="1.6"
     stroke-linecap="round" stroke-linejoin="round">
  <defs>
    <linearGradient id="shieldGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ff8a95"/>
      <stop offset="55%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#2dd4bf"/>
    </linearGradient>
  </defs>
  <path d="M12 2.6 4.5 5.4v6.1c0 4.7 3.2 8.4 7.5 9.9 4.3-1.5 7.5-5.2 7.5-9.9V5.4L12 2.6Z"
        stroke="url(#shieldGrad)"/>
  <path d="m8.7 11.8 2.3 2.4 4.3-4.6" stroke="#8bf0e1"/>
</svg>
"""

CHECK_SVG = """
<svg viewBox="0 0 24 24" fill="none" stroke="#2dd4bf" stroke-width="2.2"
     stroke-linecap="round" stroke-linejoin="round">
  <path d="m5 12.5 4.4 4.5L19 6.8"/>
</svg>
"""

BRAND = """
<div class="brand">
  <div class="brand-mark">Y</div>
  <div>
    <div class="brand-name">YODHAV</div>
    <div class="brand-sub">Dual-Mode Safety</div>
  </div>
</div>
"""

SIDE_HELP = """
<div class="side-card">
  <div class="sc-title">Real emergency</div>
  <div class="sc-body">If life is in immediate danger, call <b>112</b> or your local police
  station directly. This site is an innovation prototype.</div>
</div>
"""

SIDE_STATUS = """
<div class="side-status"><span class="dot on"></span> Prototype online &middot; v1.1</div>
"""

TICKER_ITEMS = [
    "Silent help",
    "Safer communities",
    "10-second silent countdown",
    "SMS fallback without internet",
    "Anonymous reporting",
    "Kerala Police &middot; Excise &middot; Vimukthi",
]


def inject_css() -> None:
    """Load the shared design system once per run."""
    st.html(f"<style>{CSS}</style>")


def raw(markup: str) -> None:
    """Render trusted HTML that may contain inline SVG.

    ``st.html`` sanitises inline ``<svg>`` away, so markup with vector icons is
    rendered through markdown with raw HTML enabled instead. Newlines are
    collapsed so markdown never treats indented lines as code blocks.
    """
    flat = " ".join(line.strip() for line in markup.splitlines() if line.strip())
    st.markdown(flat, unsafe_allow_html=True)


def go(page: str) -> None:
    """Navigate to a page (used as a button callback)."""
    st.session_state["nav"] = page


def sidebar() -> str:
    with st.sidebar:
        st.html(BRAND)
        page = st.radio(
            "Navigate",
            PAGES,
            key="nav",
            label_visibility="collapsed",
        )
        st.html(SIDE_HELP)
        st.html(SIDE_STATUS)
    return page or PAGES[0]


def sec(eyebrow: str, title: str, sub: str | None = None, tone: str = "") -> None:
    tone_cls = f" {tone}" if tone else ""
    sub_html = f'<p class="sec-sub">{sub}</p>' if sub else ""
    st.html(
        f'<div class="sec-head">'
        f'<div class="eyebrow{tone_cls}">{eyebrow}</div>'
        f'<h2 class="sec-title">{title}</h2>'
        f"{sub_html}</div>"
    )


def ticker(items: list[str] | None = None) -> None:
    items = items or TICKER_ITEMS
    row = "".join(f"<span>{item}</span>" for item in items)
    st.html(
        f'<div class="ticker"><div class="ticker-track">{row}{row}</div></div>'
    )


def footer() -> None:
    st.html(
        '<div class="footer">'
        "<span><b>Yodhav</b> Smart Dual-Mode Safety System</span>"
        "<span>YIP Innovation Project &middot; Concept prototype</span>"
        "<span>Silent help &middot; Safer communities</span>"
        "</div>"
    )


def stat(value: str, unit: str, label: str, index: int) -> str:
    unit_html = f"<small>{unit}</small>" if unit else ""
    return (
        f'<div class="stat s{index}"><div class="num">{value}{unit_html}</div>'
        f'<div class="lbl">{label}</div></div>'
    )


def chip(text: str, tone: str = "") -> str:
    cls = f"pill {tone}".strip()
    return f'<span class="{cls}">{text}</span>'
