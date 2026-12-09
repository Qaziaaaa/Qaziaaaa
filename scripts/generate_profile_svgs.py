#!/usr/bin/env python3
"""Generate cohesive, zero-overflow, high-clarity animated editorial SVGs for Qaziaaaa's GitHub profile."""

import os
import json
import html
import datetime
import xml.etree.ElementTree as ET

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT_DIR, "assets", "profile")
os.makedirs(OUT_DIR, exist_ok=True)

# Unified Cyber-Slate + Electric Cyan / Indigo Palette
BG_DARK = "#020617"
BG_MID = "#0B1120"
SURFACE = "#0F172A"
BORDER = "#1E293B"
CYAN = "#22D3EE"
SKY = "#38BDF8"
INDIGO = "#818CF8"
TEXT_MAIN = "#F8FAFC"
TEXT_BODY = "#E2E8F0"
TEXT_MUTED = "#94A3B8"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def est_width(text: str, font_size: float, family: str = "sans") -> float:
    """Conservative text width estimator to guarantee zero box overflow."""
    factor = {"mono": 0.63, "sans": 0.56, "sans-bold": 0.60, "serif": 0.54}.get(family, 0.58)
    return len(text) * font_size * factor


def assert_fits(label: str, text: str, font_size: float, max_width: float, family: str = "sans"):
    w = est_width(text, font_size, family)
    if w > max_width:
        raise ValueError(f"OVERFLOW in {label}: '{text}' est_width={w:.1f}px > max={max_width:.1f}px")


def write_svg(filename: str, content: str):
    path = os.path.join(OUT_DIR, filename)
    ET.fromstring(content)  # Validate XML well-formedness
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated & verified {filename}")


def make_title(filename: str, num: str, kicker: str, prefix: str, accent: str, right_label: str, uid: str):
    assert_fits(filename, prefix + accent, 46, 980, "serif")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 128" width="1100" height="128" role="img" aria-label="{esc(num)} {esc(kicker)}: {esc(prefix)}{esc(accent)}">
  <defs>
    <linearGradient id="{uid}-line" gradientUnits="userSpaceOnUse" x1="28" y1="0" x2="1072" y2="0">
      <stop offset="0" stop-color="{CYAN}"/>
      <stop offset="0.58" stop-color="{INDIGO}"/>
      <stop offset="1" stop-color="{INDIGO}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{uid}-sheen" gradientUnits="userSpaceOnUse" x1="-300" y1="0" x2="0" y2="0">
      <stop offset="0" stop-color="{CYAN}"/>
      <stop offset="0.5" stop-color="{TEXT_MAIN}"/>
      <stop offset="1" stop-color="{SKY}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1400 0;1400 0" keyTimes="0;0.42;1" dur="6.5s" begin="1s" repeatCount="indefinite"/>
    </linearGradient>
    <radialGradient id="{uid}-pulse">
      <stop offset="0" stop-color="{TEXT_MAIN}"/>
      <stop offset="0.45" stop-color="{CYAN}" stop-opacity="0.8"/>
      <stop offset="1" stop-color="{INDIGO}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .{uid}-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .{uid}-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .{uid}-in {{ animation: {uid}-in 0.85s cubic-bezier(.16,1,.3,1) both; }}
    .{uid}-d2 {{ animation-delay: 0.14s; }}
    .{uid}-d3 {{ animation-delay: 0.3s; }}
    .{uid}-draw {{ stroke-dasharray: 1100; stroke-dashoffset: 1100; animation: {uid}-draw 1.5s cubic-bezier(.65,0,.35,1) 0.3s forwards; }}
    @keyframes {uid}-in {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes {uid}-draw {{ to {{ stroke-dashoffset: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .{uid}-in {{ animation: none; }} .{uid}-draw {{ animation: none; stroke-dashoffset: 0; }} }}
  </style>
  <g class="{uid}-in">
    <text class="{uid}-mono" x="28" y="32" font-size="14" letter-spacing="3" fill="{TEXT_MUTED}"><tspan fill="{CYAN}" font-weight="700">{esc(num)}</tspan>   {esc(kicker)}</text>
  </g>
  <g class="{uid}-in {uid}-d2">
    <text class="{uid}-serif" x="26" y="90" font-size="46" font-weight="400" letter-spacing="-0.6" fill="{TEXT_MAIN}">{esc(prefix)}<tspan font-style="italic" fill="url(#{uid}-sheen)">{esc(accent)}</tspan></text>
  </g>
  <g class="{uid}-in {uid}-d3">
    <text class="{uid}-mono" x="1072" y="32" text-anchor="end" font-size="13" letter-spacing="2.4" fill="{TEXT_MUTED}">{esc(right_label)}</text>
  </g>
  <path class="{uid}-draw" d="M28 114 H1072" stroke="url(#{uid}-line)" stroke-width="1.5"/>
  <circle cx="28" cy="114" r="7.5" fill="url(#{uid}-pulse)" opacity="0">
    <animate attributeName="cx" values="28;1072" dur="5.6s" begin="1.6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".45 0 .55 1"/>
    <animate attributeName="opacity" values="0;1;0" keyTimes="0;0.15;1" dur="5.6s" begin="1.6s" repeatCount="indefinite"/>
  </circle>
</svg>
"""
    write_svg(filename, svg)


def make_about_card():
    # Left column: x=44..616 (572px usable), Divider at x=644, Right column: x=676..1056 (380px)
    l1 = "I approach software with a web-engineering mindset —"
    l2 = "turning real ideas into fast full-stack apps & AI agents."
    l3 = "Leading teams at Saylani Tech Labs & Ads Results 24/7."
    l4 = "BS Software Engineering · University of Peshawar."
    for s in (l1, l2):
        assert_fits("about-card body", s, 17, 560, "sans")
    for s in (l3, l4):
        assert_fits("about-card meta", s, 15.5, 560, "sans")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 384" width="1100" height="384" role="img" aria-label="About Qazi Farhan Ahmad — Web and Agentic AI Engineer">
  <defs>
    <linearGradient id="ab-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG_DARK}"/>
      <stop offset="1" stop-color="{SURFACE}"/>
    </linearGradient>
    <radialGradient id="ab-glow" cx="84%" cy="18%" r="68%">
      <stop offset="0" stop-color="{INDIGO}" stop-opacity="0.24"/>
      <stop offset="0.5" stop-color="{CYAN}" stop-opacity="0.10"/>
      <stop offset="1" stop-color="{BG_DARK}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ab-border" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{CYAN}" stop-opacity="0.55"/>
      <stop offset="0.55" stop-color="{INDIGO}" stop-opacity="0.45"/>
      <stop offset="1" stop-color="{CYAN}" stop-opacity="0.2"/>
    </linearGradient>
    <pattern id="ab-grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="{CYAN}" stroke-width="0.5" opacity="0.055"/>
    </pattern>
  </defs>
  <style>
    .ab-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .ab-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .ab-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", serif; }}
  </style>

  <rect width="1100" height="384" rx="20" fill="url(#ab-bg)"/>
  <rect width="1100" height="384" rx="20" fill="url(#ab-grid)"/>
  <rect width="1100" height="384" rx="20" fill="url(#ab-glow)"/>
  <rect x="1" y="1" width="1098" height="382" rx="19" fill="none" stroke="url(#ab-border)" stroke-width="1.5"/>

  <!-- Left Narrative (x=44..616) -->
  <g transform="translate(44, 46)">
    <circle cx="7" cy="9" r="5" fill="{CYAN}">
      <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="22" y="14" class="ab-mono" font-size="13.5" letter-spacing="2.2" fill="{CYAN}">WEB &amp; AGENTIC AI ENGINEER · PESHAWAR</text>

    <text x="0" y="68" class="ab-serif" font-size="32" fill="{TEXT_MAIN}">Engineering clean web platforms</text>
    <text x="0" y="108" class="ab-serif" font-size="32" fill="{CYAN}" font-style="italic">&amp; autonomous agentic AI systems.</text>

    <text x="0" y="162" class="ab-sans" font-size="17" fill="{TEXT_BODY}">{esc(l1)}</text>
    <text x="0" y="190" class="ab-sans" font-size="17" fill="{TEXT_BODY}">{esc(l2)}</text>

    <text x="0" y="242" class="ab-sans" font-size="15.5" fill="{TEXT_MUTED}">Leading teams at <tspan fill="{TEXT_MAIN}" font-weight="600">Saylani Tech Labs</tspan> &amp; <tspan fill="{TEXT_MAIN}" font-weight="600">Ads Results 24/7</tspan>.</text>
    <text x="0" y="270" class="ab-sans" font-size="15.5" fill="{TEXT_MUTED}"><tspan fill="{TEXT_MAIN}" font-weight="600">BS Software Engineering</tspan> · University of Peshawar.</text>
  </g>

  <line x1="644" y1="38" x2="644" y2="346" stroke="{BORDER}" stroke-width="1.4"/>

  <!-- Right Focus Pillars (x=676..1056) -->
  <g transform="translate(676, 44)">
    <rect x="0" y="0" width="380" height="136" rx="16" fill="{BG_MID}" fill-opacity="0.92" stroke="{CYAN}" stroke-opacity="0.4"/>
    <circle cx="24" cy="32" r="4.5" fill="{CYAN}">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="38" y="37" class="ab-mono" font-size="13" letter-spacing="1.8" fill="{CYAN}">01 · WEB ENGINEERING</text>
    <text x="22" y="74" class="ab-sans" font-size="19" font-weight="700" fill="{TEXT_MAIN}">Production Full-Stack Apps</text>
    <text x="22" y="106" class="ab-sans" font-size="15" fill="{TEXT_MUTED}">Next.js · React · TypeScript · MERN</text>

    <rect x="0" y="160" width="380" height="136" rx="16" fill="{BG_MID}" fill-opacity="0.92" stroke="{INDIGO}" stroke-opacity="0.45"/>
    <circle cx="24" cy="192" r="4.5" fill="{INDIGO}">
      <animate attributeName="opacity" values="0.25;1;0.25" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="38" y="197" class="ab-mono" font-size="13" letter-spacing="1.8" fill="{INDIGO}">02 · AGENTIC AI SYSTEMS</text>
    <text x="22" y="234" class="ab-sans" font-size="19" font-weight="700" fill="{TEXT_MAIN}">Autonomous Agents &amp; RAG</text>
    <text x="22" y="266" class="ab-sans" font-size="15" fill="{TEXT_MUTED}">LangGraph · LangChain · Groq · Gemini</text>
  </g>
</svg>
"""
    write_svg("about-card.svg", svg)


def make_project_card(
    filename: str,
    uid: str,
    index_tag: str,
    category: str,
    title: str,
    line1: str,
    line2: str,
    highlights: list,
    tags: list,
    accent: str,
    accent2: str,
    motif_type: str,
):
    # Left content area: x=44..716 (672px). Right motif: x=756..1056 (300px). Gap: 40px.
    assert_fits(f"{filename} title", title, 34, 668, "serif")
    assert_fits(f"{filename} line1", line1, 16.5, 668, "sans")
    assert_fits(f"{filename} line2", line2, 16.5, 668, "sans")

    # 3 Highlight boxes: width=212, gap=18 => 3*212 + 2*18 = 672px
    hl_svg = []
    for i, (h_top, h_bot) in enumerate(highlights):
        assert_fits(f"{filename} hl_top[{i}]", h_top, 15, 184, "sans-bold")
        assert_fits(f"{filename} hl_bot[{i}]", h_bot, 12, 184, "mono")
        x = i * 230
        hl_svg.append(f"""
      <g transform="translate({x}, 0)">
        <rect width="212" height="72" rx="12" fill="{BG_MID}" fill-opacity="0.94" stroke="{accent}" stroke-opacity="0.34"/>
        <text x="15" y="30" class="{uid}-sans" font-size="15" font-weight="700" fill="{TEXT_MAIN}">{esc(h_top)}</text>
        <text x="15" y="54" class="{uid}-mono" font-size="12" fill="{TEXT_MUTED}">{esc(h_bot)}</text>
      </g>""")
    hl_block = "".join(hl_svg)

    # Stack pills (single clean row, guaranteed <= 672px)
    pill_svg = []
    px = 0
    for tag in tags:
        w = max(84, int(est_width(tag, 13, "mono") + 30))
        pill_svg.append(
            f'<rect x="{px}" y="0" width="{w}" height="32" rx="16" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.45"/>'
            f'<text x="{px + w / 2:.1f}" y="21" text-anchor="middle" class="{uid}-mono" font-size="13" fill="{TEXT_BODY}">{esc(tag)}</text>'
        )
        px += w + 10
    if px - 10 > 672:
        raise ValueError(f"OVERFLOW in {filename} pills: {px - 10}px > 672px")
    pills_block = "\n      ".join(pill_svg)

    # Right Motif: 300x284 at x=756, y=44
    if motif_type == "portal":
        motif = f"""
    <rect x="0" y="0" width="300" height="284" rx="16" fill="#070D1A" stroke="{accent}" stroke-opacity="0.38"/>
    <rect x="0" y="0" width="300" height="34" rx="16" fill="{SURFACE}"/>
    <circle cx="20" cy="17" r="4.5" fill="{CYAN}" opacity="0.85"/><circle cx="36" cy="17" r="4.5" fill="{INDIGO}" opacity="0.85"/><circle cx="52" cy="17" r="4.5" fill="{SKY}" opacity="0.5"/>
    <rect x="76" y="11" width="160" height="12" rx="6" fill="{BORDER}"/>
    <rect x="18" y="52" width="264" height="64" rx="10" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.45"/>
    <rect x="30" y="68" width="144" height="10" rx="5" fill="{TEXT_MAIN}" opacity="0.88"/>
    <rect x="30" y="88" width="204" height="7" rx="3.5" fill="{TEXT_MUTED}" opacity="0.65"/>
    <rect x="18" y="132" width="124" height="66" rx="10" fill="{SURFACE}" stroke="{BORDER}"/>
    <rect x="158" y="132" width="124" height="66" rx="10" fill="{SURFACE}" stroke="{BORDER}"/>
    <rect x="30" y="150" width="68" height="9" rx="4.5" fill="{accent}" opacity="0.85"/>
    <rect x="30" y="170" width="92" height="6" rx="3" fill="#64748B"/>
    <rect x="170" y="150" width="72" height="9" rx="4.5" fill="{accent2}" opacity="0.85"/>
    <rect x="170" y="170" width="92" height="6" rx="3" fill="#64748B"/>
    <rect x="18" y="216" width="264" height="48" rx="10" fill="{SURFACE}" stroke="{accent}" stroke-opacity="0.3"/>
    <circle cx="38" cy="240" r="6" fill="{CYAN}"><animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/></circle>
    <text x="54" y="245" class="{uid}-mono" font-size="12.5" fill="{TEXT_BODY}">LIVE · PRODUCTION</text>
"""
    elif motif_type == "agent":
        motif = f"""
    <rect x="0" y="0" width="300" height="284" rx="16" fill="#070D1A" stroke="{accent}" stroke-opacity="0.38"/>
    <text x="18" y="30" class="{uid}-mono" font-size="12" letter-spacing="1.8" fill="{accent}">AGENT GRAPH · LIVE</text>
    <line x1="60" y1="96" x2="150" y2="96" stroke="{accent}" stroke-width="1.8" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.2s" repeatCount="indefinite"/>
    </line>
    <line x1="150" y1="96" x2="240" y2="96" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.2s" repeatCount="indefinite"/>
    </line>
    <line x1="150" y1="96" x2="150" y2="188" stroke="{accent}" stroke-width="1.8" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.4s" repeatCount="indefinite"/>
    </line>
    <line x1="150" y1="188" x2="240" y2="188" stroke="{CYAN}" stroke-width="1.8" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.4s" repeatCount="indefinite"/>
    </line>
    <g transform="translate(18, 70)"><rect width="80" height="52" rx="10" fill="{SURFACE}" stroke="{accent}"/><text x="40" y="31" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{TEXT_MAIN}">INPUT</text></g>
    <g transform="translate(110, 70)"><rect width="80" height="52" rx="10" fill="{SURFACE}" stroke="{accent2}" stroke-width="1.8"/><text x="40" y="31" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{accent}">ROUTER</text></g>
    <g transform="translate(202, 70)"><rect width="80" height="52" rx="10" fill="{SURFACE}" stroke="{accent}"/><text x="40" y="31" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{TEXT_MAIN}">TOOLS</text></g>
    <g transform="translate(110, 162)"><rect width="80" height="52" rx="10" fill="{SURFACE}" stroke="{accent2}"/><text x="40" y="31" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{TEXT_BODY}">MEMORY</text></g>
    <g transform="translate(202, 162)"><rect width="80" height="52" rx="10" fill="{SURFACE}" stroke="{CYAN}"/><text x="40" y="31" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{CYAN}">ACTION</text></g>
    <circle cx="150" cy="96" r="5" fill="{accent}"><animate attributeName="r" values="4;7;4" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0.35;1" dur="2s" repeatCount="indefinite"/></circle>
    <text x="18" y="256" class="{uid}-mono" font-size="12" fill="{TEXT_MUTED}">STATEFUL · TOOL-CALLING</text>
"""
    else:
        motif = f"""
    <rect x="0" y="0" width="300" height="284" rx="16" fill="#070D1A" stroke="{accent}" stroke-opacity="0.38"/>
    <text x="18" y="30" class="{uid}-mono" font-size="12" letter-spacing="1.8" fill="{accent}">SYSTEM TELEMETRY</text>
    <g transform="translate(22, 62)">
      <rect x="0" y="84" width="26" height="66" rx="5" fill="{accent}" opacity="0.4"/>
      <rect x="38" y="58" width="26" height="92" rx="5" fill="{accent}" opacity="0.62"/>
      <rect x="76" y="70" width="26" height="80" rx="5" fill="{accent2}" opacity="0.65"/>
      <rect x="114" y="32" width="26" height="118" rx="5" fill="{accent}" opacity="0.85"/>
      <rect x="152" y="46" width="26" height="104" rx="5" fill="{accent2}" opacity="0.8"/>
      <rect x="190" y="14" width="26" height="136" rx="5" fill="{CYAN}" opacity="0.95"/>
      <rect x="228" y="26" width="26" height="124" rx="5" fill="{SKY}" opacity="0.9"/>
    </g>
    <path d="M 35 134 L 73 108 L 111 120 L 149 84 L 187 96 L 225 66 L 263 78" fill="none" stroke="{TEXT_MAIN}" stroke-width="2.2" stroke-linecap="round"/>
    <circle cx="225" cy="66" r="5.5" fill="{CYAN}"><animate attributeName="r" values="4;7.5;4" dur="2s" repeatCount="indefinite"/></circle>
    <line x1="18" y1="228" x2="282" y2="228" stroke="{BORDER}"/>
    <text x="18" y="256" class="{uid}-mono" font-size="12" fill="{TEXT_MUTED}">REAL-TIME · SCALABLE API</text>
"""

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 372" width="1100" height="372" role="img" aria-label="{esc(title)} — {esc(line1)}">
  <defs>
    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG_DARK}"/>
      <stop offset="1" stop-color="{SURFACE}"/>
    </linearGradient>
    <radialGradient id="{uid}-glow" cx="88%" cy="18%" r="65%">
      <stop offset="0" stop-color="{accent}" stop-opacity="0.20"/>
      <stop offset="0.55" stop-color="{accent2}" stop-opacity="0.08"/>
      <stop offset="1" stop-color="{BG_DARK}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{uid}-border" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{accent}" stop-opacity="0.65"/>
      <stop offset="0.55" stop-color="{accent2}" stop-opacity="0.45"/>
      <stop offset="1" stop-color="{accent}" stop-opacity="0.2"/>
    </linearGradient>
  </defs>
  <style>
    .{uid}-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .{uid}-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .{uid}-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", serif; }}
  </style>

  <rect width="1100" height="372" rx="20" fill="url(#{uid}-bg)"/>
  <rect width="1100" height="372" rx="20" fill="url(#{uid}-glow)"/>
  <rect x="1" y="1" width="1098" height="370" rx="19" fill="none" stroke="url(#{uid}-border)" stroke-width="1.4"/>

  <g transform="translate(44, 44)">
    <text x="0" y="15" class="{uid}-mono" font-size="13" letter-spacing="2.4" fill="{accent}">{esc(index_tag)}   ·   <tspan fill="{TEXT_MUTED}">{esc(category)}</tspan></text>
    <text x="0" y="62" class="{uid}-serif" font-size="34" fill="{TEXT_MAIN}">{esc(title)}</text>
    <text x="0" y="102" class="{uid}-sans" font-size="16.5" fill="{TEXT_BODY}">{esc(line1)}</text>
    <text x="0" y="128" class="{uid}-sans" font-size="16.5" fill="{TEXT_MUTED}">{esc(line2)}</text>

    <g transform="translate(0, 156)">{hl_block}
    </g>

    <g transform="translate(0, 252)">
      {pills_block}
    </g>
  </g>

  <g transform="translate(756, 44)">{motif}
  </g>
</svg>
"""
    write_svg(filename, svg)


def make_more_projects():
    projects = [
        ("RAG-Chatbot", "Streaming AI Q&A over docs", "MERN · Groq · Jina AI"),
        ("StudyFlow AI", "AI study planner & scheduler", "TypeScript · MERN"),
        ("SMIT Bootcamp LMS", "Cohorts, tasks & attendance", "MERN · React"),
        ("Liquid Reveal", "Zero-dependency WebGL hero", "WebGL · JavaScript"),
        ("Social Media Platform", "Real-time feed & Docker API", "TypeScript · Express"),
        ("Hotel Booking System", "Dynamic pricing & bookings", "MERN · PostgreSQL"),
    ]
    cards = []
    # 3 cols x 2 rows: 36 + 3*328 + 2*22 = 1064 (36px left & right margins)
    for i, (name, desc, stack) in enumerate(projects):
        assert_fits(f"more-projects name {name}", name, 17.5, 272, "sans-bold")
        assert_fits(f"more-projects desc {name}", desc, 14.5, 288, "sans")
        assert_fits(f"more-projects stack {name}", stack, 12.5, 288, "mono")
        col = i % 3
        row = i // 3
        x = 36 + col * 350
        y = 34 + row * 150
        accent = CYAN if i % 2 == 0 else INDIGO
        cards.append(f"""
  <g transform="translate({x}, {y})">
    <rect width="328" height="130" rx="15" fill="{BG_MID}" fill-opacity="0.92" stroke="{accent}" stroke-opacity="0.34"/>
    <circle cx="22" cy="30" r="4" fill="{accent}"/>
    <text x="36" y="36" class="mp-sans" font-size="17.5" font-weight="700" fill="{TEXT_MAIN}">{esc(name)}</text>
    <text x="22" y="68" class="mp-sans" font-size="14.5" fill="{TEXT_BODY}">{esc(desc)}</text>
    <text x="22" y="104" class="mp-mono" font-size="12.5" fill="{accent}">{esc(stack)}</text>
  </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 348" width="1100" height="348" role="img" aria-label="Additional Shipped Projects">
  <defs>
    <linearGradient id="mp-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG_DARK}"/>
      <stop offset="1" stop-color="{SURFACE}"/>
    </linearGradient>
  </defs>
  <style>
    .mp-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .mp-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
  </style>
  <rect width="1100" height="348" rx="20" fill="url(#mp-bg)"/>
  <rect x="1" y="1" width="1098" height="346" rx="19" fill="none" stroke="{BORDER}" stroke-width="1.4"/>
  {"".join(cards)}
</svg>
"""
    write_svg("more-projects.svg", svg)


def make_toolkit_grid():
    categories = [
        ("01 · LANGUAGES", CYAN, ["TypeScript", "JavaScript", "Python", "HTML5", "CSS3"]),
        ("02 · FRONTEND", SKY, ["React 19", "Next.js", "Vite", "Tailwind", "GSAP"]),
        ("03 · BACKEND", CYAN, ["Node.js", "Express", "REST APIs", "WebSockets", "JWT"]),
        ("04 · AGENTIC AI", INDIGO, ["LangGraph", "LangChain", "LangSmith", "RAG", "Groq", "Gemini"]),
        ("05 · DATA & CLOUD", SKY, ["MongoDB", "PostgreSQL", "Supabase", "Redis", "Prisma"]),
        ("06 · DEVOPS", INDIGO, ["Docker", "Vercel", "GitHub", "Streamlit", "Postman"]),
    ]
    cards = []
    card_w, card_h = 328, 174
    for idx, (cat, color, items) in enumerate(categories):
        col = idx % 3
        row = idx // 3
        x = 36 + col * 350
        y = 34 + row * 194
        pills = []
        px, py = 18, 54
        for item in items:
            w = max(72, int(est_width(item, 12.5, "mono") + 24))
            if px + w > card_w - 18:
                px = 18
                py += 38
            if py + 28 > card_h - 14:
                raise ValueError(f"OVERFLOW in toolkit-grid {cat}: pill '{item}' reaches y={py + 28} > {card_h - 14}")
            pills.append(
                f'<rect x="{px}" y="{py}" width="{w}" height="28" rx="14" fill="{color}" fill-opacity="0.13" stroke="{color}" stroke-opacity="0.42"/>'
                f'<text x="{px + w / 2:.1f}" y="{py + 19}" text-anchor="middle" class="tk-mono" font-size="12.5" fill="{TEXT_BODY}">{esc(item)}</text>'
            )
            px += w + 8
        cards.append(f"""
  <g transform="translate({x}, {y})">
    <rect width="{card_w}" height="{card_h}" rx="15" fill="{BG_MID}" fill-opacity="0.92" stroke="{color}" stroke-opacity="0.34"/>
    <circle cx="20" cy="28" r="4" fill="{color}"/>
    <text x="34" y="33" class="tk-mono" font-size="13" letter-spacing="1.8" fill="{color}">{esc(cat)}</text>
    {"".join(pills)}
  </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 436" width="1100" height="436" role="img" aria-label="Technology and Agentic AI Toolkit">
  <defs>
    <linearGradient id="tk-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG_DARK}"/>
      <stop offset="1" stop-color="{SURFACE}"/>
    </linearGradient>
    <pattern id="tk-grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="{CYAN}" stroke-width="0.5" opacity="0.05"/>
    </pattern>
  </defs>
  <style>
    .tk-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
  </style>
  <rect width="1100" height="436" rx="20" fill="url(#tk-bg)"/>
  <rect width="1100" height="436" rx="20" fill="url(#tk-grid)"/>
  <rect x="1" y="1" width="1098" height="434" rx="19" fill="none" stroke="{BORDER}" stroke-width="1.4"/>
  {"".join(cards)}
</svg>
"""
    write_svg("toolkit-grid.svg", svg)


def make_contribution_snake():
    stats_path = "/tmp/qazi_gh_stats.json"
    with open(stats_path, "r", encoding="utf-8") as f:
        user = json.load(f)["data"]["user"]

    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    total = cal["totalContributions"]
    repos_count = user["repositories"]["totalCount"]
    prs_count = user["pullRequests"]["totalCount"]

    all_days = [d for w in weeks for d in w["contributionDays"]]
    active_days = sum(1 for d in all_days if d["contributionCount"] > 0)
    busiest = max(all_days, key=lambda d: d["contributionCount"])

    longest = 0
    cur = 0
    for d in all_days:
        if d["contributionCount"] > 0:
            cur += 1
            longest = max(longest, cur)
        else:
            cur = 0

    first_date = datetime.date.fromisoformat(all_days[0]["date"])
    last_date = datetime.date.fromisoformat(all_days[-1]["date"])
    busiest_date = datetime.date.fromisoformat(busiest["date"]).strftime("%d %b %Y")
    range_str = f"{first_date.strftime('%b %Y')} – {last_date.strftime('%b %Y')}"

    EMPTY_COLOR = "#111C30"
    level_colors = {
        "NONE": EMPTY_COLOR,
        "FIRST_QUARTILE": "#164E63",
        "SECOND_QUARTILE": "#0891B2",
        "THIRD_QUARTILE": "#06B6D4",
        "FOURTH_QUARTILE": "#22D3EE",
    }

    # Stacked clean layout (492px tall) so header, KPIs, and grid have ZERO collisions
    gx0, gy0 = 76, 286
    cell, gap = 14, 4
    step = cell + gap  # 18px -> 53*18 = 954px -> ends at 1030px

    # Build serpentine traversal order and map each (wi, di) -> step_index
    visit_order = []
    visit_map = {}
    for wi, w in enumerate(weeks):
        col_indices = range(len(w["contributionDays"])) if wi % 2 == 0 else range(len(w["contributionDays"]) - 1, -1, -1)
        for di in col_indices:
            idx = len(visit_order)
            visit_map[(wi, di)] = idx
            cx = gx0 + wi * step + cell / 2
            cy = gy0 + di * step + cell / 2
            visit_order.append((cx, cy))

    total_steps = max(1, len(visit_order) - 1)
    cycle_dur = 28.0  # seconds per full board eat + respawn

    cells_svg = []
    months_svg = []
    seen_months = set()

    for wi, w in enumerate(weeks):
        x = gx0 + wi * step
        first_day_dt = datetime.date.fromisoformat(w["contributionDays"][0]["date"])
        ym = (first_day_dt.year, first_day_dt.month)
        if ym not in seen_months and wi < len(weeks) - 1:
            seen_months.add(ym)
            months_svg.append(f'<text x="{x}" y="{gy0 - 14}">{first_day_dt.strftime("%b")}</text>')

        for di, d in enumerate(w["contributionDays"]):
            y = gy0 + di * step
            fill = level_colors.get(d["contributionLevel"], EMPTY_COLOR)
            if d["contributionCount"] > 0:
                # Sync exact eat moment with snake head arrival (active travel occupies 0.0 .. 0.92 of cycle)
                t_eat = max(0.004, (visit_map[(wi, di)] / total_steps) * 0.92)
                t_pre = t_eat - 0.002
                t_gone = min(0.95, t_eat + 0.012)
                assert 0 < t_pre < t_eat < t_gone < 0.96 < 1.0, (t_pre, t_eat, t_gone)
                cells_svg.append(
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.5" fill="{fill}">'
                    f'<animate attributeName="fill" dur="{cycle_dur}s" repeatCount="indefinite" '
                    f'values="{fill};{fill};#F8FAFC;{EMPTY_COLOR};{EMPTY_COLOR};{fill}" '
                    f'keyTimes="0;{t_pre:.4f};{t_eat:.4f};{t_gone:.4f};0.96;1"/>'
                    f'</rect>'
                )
            else:
                cells_svg.append(
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.5" fill="{EMPTY_COLOR}"/>'
                )

    # Smooth snake path matching exact 0..0.92 travel window, then fading briefly while board respawns
    path_d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in visit_order)
    snake_segments = []
    seg_specs = [
        (0.00, 6.4, "#F8FAFC", 1.0),
        (0.06, 5.8, CYAN, 0.95),
        (0.12, 5.2, CYAN, 0.85),
        (0.18, 4.6, SKY, 0.72),
        (0.24, 4.0, INDIGO, 0.58),
        (0.30, 3.4, INDIGO, 0.42),
    ]
    for lag, radius, color, op in seg_specs:
        # Travel path in 25.76s (92% of 28s), wait at end while grid respawns, repeat every 28s
        snake_segments.append(
            f'<circle r="{radius}" fill="{color}" opacity="{op}" filter="url(#hm-glow)">'
            f'<animateMotion dur="{cycle_dur}s" begin="{lag:.2f}s" repeatCount="indefinite" '
            f'keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear" path="{path_d}"/>'
            f'<animate attributeName="opacity" dur="{cycle_dur}s" begin="{lag:.2f}s" repeatCount="indefinite" '
            f'values="{op};{op};0;0;{op}" keyTimes="0;0.91;0.94;0.98;1"/>'
            f'</circle>'
        )

    # 4 KPI Cards across x=40..1060 (4 * 240 + 3 * 20 = 1020px)
    kpis = [
        ("CONTRIBUTIONS", f"{total:,}", "past 12 months", CYAN),
        ("ACTIVE DAYS", f"{active_days}", f"of {len(all_days)} days", SKY),
        ("LONGEST STREAK", f"{longest} days", "consecutive", INDIGO),
        ("BUSIEST DAY", f"{busiest['contributionCount']}", busiest_date, CYAN),
    ]
    kpi_svg = []
    for i, (k_lbl, k_val, k_sub, k_col) in enumerate(kpis):
        kx = 40 + i * 260
        kpi_svg.append(f"""
  <g transform="translate({kx}, 136)">
    <rect width="240" height="96" rx="14" fill="{BG_MID}" fill-opacity="0.92" stroke="{k_col}" stroke-opacity="0.32"/>
    <text x="18" y="26" class="hm-mono" font-size="11.5" letter-spacing="1.8" fill="{k_col}">{esc(k_lbl)}</text>
    <text x="18" y="64" class="hm-serif" font-size="34" fill="{TEXT_MAIN}">{esc(k_val)}</text>
    <text x="18" y="84" class="hm-mono" font-size="11.5" fill="{TEXT_MUTED}">{esc(k_sub)}</text>
  </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 484" width="1100" height="484" role="img" aria-label="GitHub contributions for Qaziaaaa: {total} contributions, {active_days} active days, {longest} day longest streak">
  <defs>
    <linearGradient id="hm-bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{BG_DARK}"/>
      <stop offset="1" stop-color="{SURFACE}"/>
    </linearGradient>
    <radialGradient id="hm-light" cx="88%" cy="0%" r="70%">
      <stop offset="0" stop-color="{INDIGO}" stop-opacity="0.24"/>
      <stop offset="0.5" stop-color="{CYAN}" stop-opacity="0.08"/>
      <stop offset="1" stop-color="{BG_DARK}" stop-opacity="0"/>
    </radialGradient>
    <filter id="hm-glow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="2.6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <style>
    .hm-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", serif; }}
    .hm-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    @media (prefers-reduced-motion: reduce) {{ .hm-motion {{ display: none; }} }}
  </style>

  <rect width="1100" height="484" rx="20" fill="url(#hm-bg)"/>
  <rect width="1100" height="484" rx="20" fill="url(#hm-light)"/>
  <rect x="1" y="1" width="1098" height="482" rx="19" fill="none" stroke="{CYAN}" stroke-opacity="0.28" stroke-width="1.3"/>

  <!-- Top Header -->
  <text class="hm-mono" x="40" y="46" font-size="13" letter-spacing="2.6" fill="{CYAN}">COMMIT LOG · REAL GITHUB ACTIVITY</text>
  <text class="hm-serif" x="38" y="90" font-size="32" fill="{TEXT_MAIN}">A year of shipping, <tspan font-style="italic" fill="{CYAN}">one square</tspan> at a time.</text>
  <text class="hm-mono" x="1060" y="46" text-anchor="end" font-size="12.5" fill="{TEXT_MUTED}">{repos_count} REPOS · {prs_count} PRS · {range_str.upper()}</text>

  <!-- 4 Clean KPI Cards -->
  {"".join(kpi_svg)}

  <!-- Month & Day Labels -->
  <g class="hm-mono" font-size="12" fill="{TEXT_MUTED}">
    {"".join(months_svg)}
  </g>
  <g class="hm-mono" font-size="11.5" fill="{TEXT_MUTED}" text-anchor="end">
    <text x="64" y="{gy0 + 1 * step + 11}">Mon</text>
    <text x="64" y="{gy0 + 3 * step + 11}">Wed</text>
    <text x="64" y="{gy0 + 5 * step + 11}">Fri</text>
  </g>

  <!-- Contribution Grid (squares flash & get eaten as snake passes!) -->
  <g>
    {"".join(cells_svg)}
  </g>

  <!-- Animated Glowing Snake -->
  <g class="hm-motion">
    {"".join(snake_segments)}
  </g>

  <!-- Legend -->
  <g transform="translate(40, 442)">
    <text x="0" y="12" class="hm-mono" font-size="12" fill="{TEXT_MUTED}">LIVE SNAPSHOT · @Qaziaaaa</text>
    <g transform="translate(832, 0)">
      <text x="0" y="12" class="hm-mono" font-size="12" fill="{TEXT_MUTED}">Less</text>
      <rect x="42" y="1" width="13" height="13" rx="3" fill="#111C30"/>
      <rect x="60" y="1" width="13" height="13" rx="3" fill="#164E63"/>
      <rect x="78" y="1" width="13" height="13" rx="3" fill="#0891B2"/>
      <rect x="96" y="1" width="13" height="13" rx="3" fill="#06B6D4"/>
      <rect x="114" y="1" width="13" height="13" rx="3" fill="#22D3EE"/>
      <text x="136" y="12" class="hm-mono" font-size="12" fill="{TEXT_MUTED}">More</text>
    </g>
  </g>
</svg>
"""
    write_svg("contribution-snake.svg", svg)


def make_experience_certs():
    # Left: x=40..532 (492px), Divider x=556, Right: x=584..1060 (476px)
    exp_items = [
        ("Full-Stack Engineer & Team Lead", "Saylani Tech Labs · Jul 2026 – Present", CYAN),
        ("MERN Stack Team Lead", "Ads Results 24/7 · May 2026 – Present", INDIGO),
        ("Core Team Member (CSS Portal)", "CSS Society, UOP · Feb 2026 – Present", SKY),
        ("Freelance Web Developer", "Digital Dream Web · Jan 2025 – Present", CYAN),
    ]
    exp_svg = []
    for i, (role, meta, col) in enumerate(exp_items):
        assert_fits(f"exp role {role}", role, 18, 450, "sans-bold")
        assert_fits(f"exp meta {meta}", meta, 13.5, 450, "mono")
        y = 48 + i * 78
        exp_svg.append(f"""
    <g transform="translate(0, {y})">
      <circle cx="10" cy="9" r="5.5" fill="{col}"/>
      <text x="30" y="14" class="ex-sans" font-size="18" font-weight="700" fill="{TEXT_MAIN}">{esc(role)}</text>
      <text x="30" y="38" class="ex-mono" font-size="13.5" fill="{TEXT_MUTED}">{esc(meta)}</text>
    </g>""")

    certs = [
        ("Google AI Essentials", "Google · 2026", CYAN),
        ("Prompt Engineering", "Google · 2026", CYAN),
        ("Web & Mobile Dev", "Saylani SMIT · 2024–26", SKY),
        ("Intro to ML", "Kaggle · 2026", INDIGO),
    ]
    cert_svg = []
    for i, (c_title, c_meta, col) in enumerate(certs):
        assert_fits(f"cert title {c_title}", c_title, 16, 198, "sans-bold")
        assert_fits(f"cert meta {c_meta}", c_meta, 12.5, 198, "mono")
        cx = (i % 2) * 246
        cy = 128 + (i // 2) * 106
        cert_svg.append(f"""
    <g transform="translate({cx}, {cy})">
      <rect width="230" height="90" rx="14" fill="{BG_MID}" stroke="{BORDER}"/>
      <text x="16" y="36" class="ex-sans" font-size="16" font-weight="700" fill="{TEXT_MAIN}">{esc(c_title)}</text>
      <text x="16" y="64" class="ex-mono" font-size="12.5" fill="{col}">{esc(c_meta)}</text>
    </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 412" width="1100" height="412" role="img" aria-label="Experience, Leadership and Certifications">
  <defs>
    <linearGradient id="ex-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG_DARK}"/>
      <stop offset="1" stop-color="{SURFACE}"/>
    </linearGradient>
  </defs>
  <style>
    .ex-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .ex-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
  </style>

  <rect width="1100" height="412" rx="20" fill="url(#ex-bg)"/>
  <rect x="1" y="1" width="1098" height="410" rx="19" fill="none" stroke="{BORDER}" stroke-width="1.4"/>

  <!-- Left: Experience -->
  <g transform="translate(40, 40)">
    <text x="0" y="14" class="ex-mono" font-size="13.5" letter-spacing="2.2" fill="{CYAN}">EXPERIENCE &amp; LEADERSHIP</text>
    <line x1="10" y1="48" x2="10" y2="306" stroke="{BORDER}" stroke-width="2"/>
    {"".join(exp_svg)}
  </g>

  <line x1="556" y1="40" x2="556" y2="372" stroke="{BORDER}" stroke-width="1.3"/>

  <!-- Right: Education & Certifications -->
  <g transform="translate(584, 40)">
    <text x="0" y="14" class="ex-mono" font-size="13.5" letter-spacing="2.2" fill="{INDIGO}">EDUCATION &amp; CERTIFICATIONS</text>

    <rect x="0" y="38" width="476" height="74" rx="14" fill="{BG_MID}" stroke="{CYAN}" stroke-opacity="0.38"/>
    <text x="18" y="68" class="ex-sans" font-size="17.5" font-weight="700" fill="{TEXT_MAIN}">BS Software Engineering</text>
    <text x="18" y="94" class="ex-mono" font-size="13" fill="{TEXT_MUTED}">University of Peshawar · 2024 – 2028</text>
    {"".join(cert_svg)}
  </g>
</svg>
"""
    write_svg("experience-certs.svg", svg)


def make_footer_signature():
    sparks = [
        (140, 1.4, 6.2, 0.4, CYAN), (230, 1.7, 5.4, 1.2, INDIGO),
        (320, 1.2, 7.1, 2.0, CYAN), (410, 1.5, 5.8, 0.7, SKY),
        (510, 1.3, 6.6, 2.8, CYAN), (620, 1.8, 5.2, 1.0, INDIGO),
        (720, 1.4, 6.9, 3.1, CYAN), (810, 1.6, 5.6, 0.3, SKY),
        (900, 1.3, 7.3, 1.8, CYAN), (980, 1.7, 6.0, 2.4, INDIGO),
    ]
    spark_nodes = "\n    ".join(
        f'<circle cx="{cx}" cy="222" r="{r}" fill="{c}"><animate attributeName="cy" values="224;42" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0.9;0" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/></circle>'
        for cx, r, dur, beg, c in sparks
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 228" width="1100" height="228" role="img" aria-label="Qazi Farhan Ahmad — Engineering web platforms and agentic AI systems that ship.">
  <defs>
    <linearGradient id="sig-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG_DARK}"/>
      <stop offset="1" stop-color="{SURFACE}"/>
    </linearGradient>
    <radialGradient id="sig-glow" cx="50%" cy="65%" r="60%">
      <stop offset="0" stop-color="{CYAN}" stop-opacity="0.18"/>
      <stop offset="0.5" stop-color="{INDIGO}" stop-opacity="0.10"/>
      <stop offset="1" stop-color="{BG_DARK}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sig-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{INDIGO}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{CYAN}"/>
      <stop offset="1" stop-color="{INDIGO}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .sig-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", serif; }}
    .sig-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .sig-name {{
      stroke: {CYAN}; stroke-width: 1.2; fill: {TEXT_MAIN}; fill-opacity: 0;
      stroke-dasharray: 1200; stroke-dashoffset: 1200;
      animation: sig-write 3.2s cubic-bezier(.65,0,.35,1) 0.25s forwards;
    }}
    .sig-rule {{ stroke-dasharray: 900; stroke-dashoffset: 900; animation: sig-draw 2s cubic-bezier(.65,0,.35,1) 1.4s forwards; }}
    .sig-in {{ animation: sig-in 1.2s ease 2.2s both; }}
    @keyframes sig-write {{ 70% {{ stroke-dashoffset: 0; fill-opacity: 0; }} 100% {{ stroke-dashoffset: 0; fill-opacity: 1; }} }}
    @keyframes sig-draw {{ to {{ stroke-dashoffset: 0; }} }}
    @keyframes sig-in {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .sig-name {{ animation: none; stroke-dashoffset: 0; fill-opacity: 1; }}
      .sig-rule {{ animation: none; stroke-dashoffset: 0; }}
      .sig-in {{ animation: none; }}
    }}
  </style>

  <rect width="1100" height="228" rx="20" fill="url(#sig-bg)"/>
  <rect width="1100" height="228" rx="20" fill="url(#sig-glow)"/>
  <rect x="1" y="1" width="1098" height="226" rx="19" fill="none" stroke="{BORDER}" stroke-width="1.4"/>

  <g opacity="0.9">
    {spark_nodes}
  </g>

  <text class="sig-serif sig-name" x="550" y="108" text-anchor="middle" font-size="64" font-style="italic" font-weight="400" letter-spacing="-0.5">Qazi Farhan Ahmad</text>
  <path class="sig-rule" d="M180 138 H920" stroke="url(#sig-line)" stroke-width="1.4"/>
  <text class="sig-mono sig-in" x="550" y="178" text-anchor="middle" font-size="14" letter-spacing="2.2" fill="{TEXT_BODY}">ENGINEERING WEB PLATFORMS &amp; AGENTIC AI SYSTEMS THAT SHIP.</text>
</svg>
"""
    write_svg("footer-signature.svg", svg)


def main():
    make_title("title-about.svg", "01", "ABOUT", "Hello, I'm ", "Qazi.", "WHO I AM", "ta")
    make_about_card()

    make_title("title-work.svg", "02", "SELECTED WORK", "Products, ", "built to ship.", "FLAGSHIP PROJECTS", "tw")
    make_project_card(
        "project-css-uop.svg", "p1", "01", "FLAGSHIP WEB PLATFORM",
        "CSS Society UOP Portal",
        "Official Computing Students Society portal at UOP —",
        "events, galleries, alumni directory & certificates.",
        [("Live Production", "cssuop.org"), ("Frontend Lead", "Wireframe to Deploy"), ("Community Scale", "Events & Certs")],
        ["React 19", "TypeScript", "Tailwind CSS"],
        CYAN, SKY, "portal",
    )
    make_project_card(
        "project-rsg-pakistan.svg", "p2", "02", "FLAGSHIP WEB PLATFORM",
        "RSG Pakistan",
        "Full-scale web platform built with clean TypeScript,",
        "interactive sections & fast Vercel deployment.",
        [("Live Production", "rsg-pakistan.vercel"), ("Modern Stack", "Next.js + TS"), ("Polished UI", "Fast & Responsive")],
        ["TypeScript", "Next.js", "Tailwind CSS"],
        SKY, CYAN, "portal",
    )
    make_project_card(
        "project-medical-ai.svg", "p3", "03", "AI-POWERED SAAS",
        "Medical AI SaaS",
        "Healthcare practice platform with patient records,",
        "AI diagnostic assistance, analytics & RBAC.",
        [("AI Diagnostics", "Clinical Support"), ("Analytics Suite", "Live Dashboards"), ("Secure Auth", "Role-Based Access")],
        ["React", "Node.js", "MongoDB", "AI"],
        INDIGO, CYAN, "analytics",
    )
    make_project_card(
        "project-support-agent.svg", "p4", "04", "AGENTIC AI SYSTEM",
        "AI Customer Support Agent",
        "Autonomous multi-step customer support agent with",
        "stateful graphs, tool routing & LangSmith tracing.",
        [("Stateful Agent", "LangGraph Flows"), ("Observable", "LangSmith Traces"), ("Tool Calling", "Auto Routing")],
        ["LangGraph", "LangChain", "Python", "Streamlit"],
        INDIGO, SKY, "agent",
    )
    make_project_card(
        "project-policy-analyst.svg", "p5", "05", "AGENTIC AI ANALYTICS",
        "Pakistan Policy Impact Analyst",
        "AI policy analysis system evaluating legislative &",
        "socio-economic impacts with structured reasoning.",
        [("Policy Analysis", "Structured Output"), ("Domain Focus", "Pakistan Policy"), ("AI Engine", "Python Pipeline")],
        ["Python", "Agentic AI", "LLM Pipelines"],
        SKY, INDIGO, "agent",
    )
    make_project_card(
        "project-ai-planner.svg", "p6", "06", "AI PRODUCTIVITY TOOL",
        "AI Project Planner",
        "Intelligent planning workspace turning rough ideas",
        "into structured roadmaps & visual dependency flows.",
        [("Idea to Plan", "Groq LLM Powered"), ("Visual Canvas", "ReactFlow Graph"), ("Live Web App", "Instant Schedules")],
        ["TypeScript", "ReactFlow", "Groq LLM", "Vite"],
        CYAN, INDIGO, "agent",
    )
    make_project_card(
        "project-nova-ecommerce.svg", "p7", "07", "FULL-STACK COMMERCE",
        "NOVA — E-Commerce System",
        "Production MERN e-commerce platform with OTP auth,",
        "Stripe checkout, admin analytics & hardened APIs.",
        [("Stripe Payments", "Full Checkout"), ("Admin Suite", "Orders & Stock"), ("Hardened Auth", "OTP · JWT · CSRF")],
        ["React 19", "TypeScript", "MongoDB", "Stripe"],
        CYAN, SKY, "analytics",
    )

    make_more_projects()

    make_title("title-toolkit.svg", "03", "TOOLKIT", "The stack I ", "build with.", "WEB & AGENTIC AI", "tk")
    make_toolkit_grid()

    make_title("title-activity.svg", "04", "COMMIT LOG", "A year of ", "building.", "GITHUB ACTIVITY", "ac")
    make_contribution_snake()

    make_title("title-experience.svg", "05", "EXPERIENCE", "Leadership & ", "credentials.", "TRACK RECORD", "ex")
    make_experience_certs()

    make_title("title-connect.svg", "06", "CONNECT", "Let's build something ", "remarkable.", "GET IN TOUCH", "cn")
    make_footer_signature()


if __name__ == "__main__":
    main()
