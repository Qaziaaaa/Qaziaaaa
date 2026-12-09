#!/usr/bin/env python3
"""Generate cohesive, high-clarity animated editorial SVG assets for Qaziaaaa's GitHub profile."""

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


def write_svg(filename: str, content: str):
    path = os.path.join(OUT_DIR, filename)
    ET.fromstring(content)  # Validate XML
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated {filename}")


def make_title(filename: str, num: str, kicker: str, prefix: str, accent: str, right_label: str, uid: str):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 124" width="1100" height="124" role="img" aria-label="{esc(num)} {esc(kicker)}: {esc(prefix)}{esc(accent)}">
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
    <text class="{uid}-serif" x="26" y="88" font-size="48" font-weight="400" letter-spacing="-0.8" fill="{TEXT_MAIN}">{esc(prefix)}<tspan font-style="italic" fill="url(#{uid}-sheen)">{esc(accent)}</tspan></text>
  </g>
  <g class="{uid}-in {uid}-d3">
    <text class="{uid}-mono" x="1072" y="32" text-anchor="end" font-size="13" letter-spacing="2.4" fill="{TEXT_MUTED}">{esc(right_label)}</text>
  </g>
  <path class="{uid}-draw" d="M28 110 H1072" stroke="url(#{uid}-line)" stroke-width="1.5"/>
  <circle cx="28" cy="110" r="7.5" fill="url(#{uid}-pulse)" opacity="0">
    <animate attributeName="cx" values="28;1072" dur="5.6s" begin="1.6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".45 0 .55 1"/>
    <animate attributeName="opacity" values="0;1;0" keyTimes="0;0.15;1" dur="5.6s" begin="1.6s" repeatCount="indefinite"/>
  </circle>
</svg>
"""
    write_svg(filename, svg)


def make_about_card():
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 356" width="1100" height="356" role="img" aria-label="About Qazi Farhan Ahmad — Web and Agentic AI Engineer">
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

  <rect width="1100" height="356" rx="20" fill="url(#ab-bg)"/>
  <rect width="1100" height="356" rx="20" fill="url(#ab-grid)"/>
  <rect width="1100" height="356" rx="20" fill="url(#ab-glow)"/>
  <rect x="1" y="1" width="1098" height="354" rx="19" fill="none" stroke="url(#ab-border)" stroke-width="1.5"/>

  <!-- Left Narrative -->
  <g transform="translate(40, 42)">
    <circle cx="7" cy="9" r="5" fill="{CYAN}">
      <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="22" y="14" class="ab-mono" font-size="13.5" letter-spacing="2.2" fill="{CYAN}">WEB &amp; AGENTIC AI ENGINEER · PESHAWAR</text>

    <text x="0" y="64" class="ab-serif" font-size="33" fill="{TEXT_MAIN}">Engineering clean web platforms</text>
    <text x="0" y="102" class="ab-serif" font-size="33" fill="{CYAN}" font-style="italic">&amp; autonomous agentic AI systems.</text>

    <text x="0" y="152" class="ab-sans" font-size="18" fill="{TEXT_BODY}">I approach software with a web-engineering mindset — turning</text>
    <text x="0" y="180" class="ab-sans" font-size="18" fill="{TEXT_BODY}">real product ideas into fast full-stack apps and AI agents.</text>

    <text x="0" y="224" class="ab-sans" font-size="16.5" fill="{TEXT_MUTED}">Leading engineering teams at <tspan fill="{TEXT_MAIN}" font-weight="600">Saylani Tech Labs</tspan> &amp; <tspan fill="{TEXT_MAIN}" font-weight="600">Ads Results 24/7</tspan>,</text>
    <text x="0" y="250" class="ab-sans" font-size="16.5" fill="{TEXT_MUTED}">and pursuing <tspan fill="{TEXT_MAIN}" font-weight="600">BS Software Engineering</tspan> at University of Peshawar.</text>
  </g>

  <line x1="654" y1="36" x2="654" y2="320" stroke="{BORDER}" stroke-width="1.4"/>

  <!-- Right Two Focus Pillars -->
  <g transform="translate(684, 38)">
    <rect x="0" y="0" width="380" height="128" rx="16" fill="{BG_MID}" fill-opacity="0.9" stroke="{CYAN}" stroke-opacity="0.4"/>
    <circle cx="24" cy="30" r="4.5" fill="{CYAN}">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="38" y="35" class="ab-mono" font-size="13" letter-spacing="1.8" fill="{CYAN}">01 · WEB ENGINEERING</text>
    <text x="22" y="70" class="ab-sans" font-size="19" font-weight="700" fill="{TEXT_MAIN}">Production Full-Stack Apps</text>
    <text x="22" y="100" class="ab-sans" font-size="15" fill="{TEXT_MUTED}">Next.js · React · TypeScript · MERN</text>

    <rect x="0" y="150" width="380" height="128" rx="16" fill="{BG_MID}" fill-opacity="0.9" stroke="{INDIGO}" stroke-opacity="0.45"/>
    <circle cx="24" cy="180" r="4.5" fill="{INDIGO}">
      <animate attributeName="opacity" values="0.25;1;0.25" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="38" y="185" class="ab-mono" font-size="13" letter-spacing="1.8" fill="{INDIGO}">02 · AGENTIC AI SYSTEMS</text>
    <text x="22" y="220" class="ab-sans" font-size="19" font-weight="700" fill="{TEXT_MAIN}">Autonomous Agents &amp; RAG</text>
    <text x="22" y="250" class="ab-sans" font-size="15" fill="{TEXT_MUTED}">LangGraph · LangChain · Groq · Gemini</text>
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
    hl_svg = []
    for i, (h_top, h_bot) in enumerate(highlights):
        x = i * 226
        hl_svg.append(f"""
      <g transform="translate({x}, 0)">
        <rect width="214" height="66" rx="12" fill="{BG_MID}" fill-opacity="0.92" stroke="{accent}" stroke-opacity="0.32"/>
        <text x="16" y="28" class="{uid}-sans" font-size="16" font-weight="700" fill="{TEXT_MAIN}">{esc(h_top)}</text>
        <text x="16" y="50" class="{uid}-mono" font-size="12.5" fill="{TEXT_MUTED}">{esc(h_bot)}</text>
      </g>""")
    hl_block = "".join(hl_svg)

    pill_svg = []
    px = 0
    for tag in tags:
        w = max(78, int(len(tag) * 9.2 + 28))
        pill_svg.append(
            f'<rect x="{px}" y="0" width="{w}" height="30" rx="15" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.45"/>'
            f'<text x="{px + w / 2:.1f}" y="20" text-anchor="middle" class="{uid}-mono" font-size="13" fill="{TEXT_BODY}">{esc(tag)}</text>'
        )
        px += w + 10
    pills_block = "\n      ".join(pill_svg)

    if motif_type == "portal":
        motif = f"""
    <rect x="0" y="0" width="302" height="258" rx="16" fill="#070D1A" stroke="{accent}" stroke-opacity="0.38"/>
    <rect x="0" y="0" width="302" height="32" rx="16" fill="{SURFACE}"/>
    <circle cx="18" cy="16" r="4.5" fill="{CYAN}" opacity="0.85"/><circle cx="34" cy="16" r="4.5" fill="{INDIGO}" opacity="0.85"/><circle cx="50" cy="16" r="4.5" fill="{SKY}" opacity="0.5"/>
    <rect x="74" y="10" width="160" height="12" rx="6" fill="{BORDER}"/>
    <rect x="18" y="48" width="266" height="58" rx="10" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.45"/>
    <rect x="30" y="64" width="142" height="10" rx="5" fill="{TEXT_MAIN}" opacity="0.88"/>
    <rect x="30" y="82" width="204" height="7" rx="3.5" fill="{TEXT_MUTED}" opacity="0.65"/>
    <rect x="18" y="120" width="126" height="58" rx="10" fill="{SURFACE}" stroke="{BORDER}"/>
    <rect x="158" y="120" width="126" height="58" rx="10" fill="{SURFACE}" stroke="{BORDER}"/>
    <rect x="30" y="136" width="68" height="9" rx="4.5" fill="{accent}" opacity="0.85"/>
    <rect x="30" y="154" width="94" height="6" rx="3" fill="#64748B"/>
    <rect x="170" y="136" width="72" height="9" rx="4.5" fill="{accent2}" opacity="0.85"/>
    <rect x="170" y="154" width="94" height="6" rx="3" fill="#64748B"/>
    <rect x="18" y="194" width="266" height="44" rx="10" fill="{SURFACE}" stroke="{accent}" stroke-opacity="0.3"/>
    <circle cx="38" cy="216" r="6" fill="{CYAN}"><animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/></circle>
    <text x="54" y="221" class="{uid}-mono" font-size="12.5" fill="{TEXT_BODY}">LIVE · PRODUCTION</text>
"""
    elif motif_type == "agent":
        motif = f"""
    <rect x="0" y="0" width="302" height="258" rx="16" fill="#070D1A" stroke="{accent}" stroke-opacity="0.38"/>
    <text x="18" y="28" class="{uid}-mono" font-size="12" letter-spacing="1.8" fill="{accent}">AGENT GRAPH · LIVE</text>
    <line x1="60" y1="86" x2="151" y2="86" stroke="{accent}" stroke-width="1.8" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.2s" repeatCount="indefinite"/>
    </line>
    <line x1="151" y1="86" x2="242" y2="86" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.2s" repeatCount="indefinite"/>
    </line>
    <line x1="151" y1="86" x2="151" y2="174" stroke="{accent}" stroke-width="1.8" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.4s" repeatCount="indefinite"/>
    </line>
    <line x1="151" y1="174" x2="242" y2="174" stroke="{CYAN}" stroke-width="1.8" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.4s" repeatCount="indefinite"/>
    </line>
    <g transform="translate(18, 60)"><rect width="82" height="50" rx="10" fill="{SURFACE}" stroke="{accent}"/><text x="41" y="30" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{TEXT_MAIN}">INPUT</text></g>
    <g transform="translate(110, 60)"><rect width="82" height="50" rx="10" fill="{SURFACE}" stroke="{accent2}" stroke-width="1.8"/><text x="41" y="30" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{accent}">ROUTER</text></g>
    <g transform="translate(202, 60)"><rect width="82" height="50" rx="10" fill="{SURFACE}" stroke="{accent}"/><text x="41" y="30" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{TEXT_MAIN}">TOOLS</text></g>
    <g transform="translate(110, 148)"><rect width="82" height="50" rx="10" fill="{SURFACE}" stroke="{accent2}"/><text x="41" y="30" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{TEXT_BODY}">MEMORY</text></g>
    <g transform="translate(202, 148)"><rect width="82" height="50" rx="10" fill="{SURFACE}" stroke="{CYAN}"/><text x="41" y="30" text-anchor="middle" class="{uid}-mono" font-size="12" fill="{CYAN}">ACTION</text></g>
    <circle cx="151" cy="86" r="5" fill="{accent}"><animate attributeName="r" values="4;7;4" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0.35;1" dur="2s" repeatCount="indefinite"/></circle>
    <text x="18" y="234" class="{uid}-mono" font-size="11.5" fill="{TEXT_MUTED}">STATEFUL · TOOL-CALLING</text>
"""
    else:
        motif = f"""
    <rect x="0" y="0" width="302" height="258" rx="16" fill="#070D1A" stroke="{accent}" stroke-opacity="0.38"/>
    <text x="18" y="28" class="{uid}-mono" font-size="12" letter-spacing="1.8" fill="{accent}">SYSTEM TELEMETRY</text>
    <g transform="translate(22, 56)">
      <rect x="0" y="76" width="26" height="62" rx="5" fill="{accent}" opacity="0.4"/>
      <rect x="38" y="52" width="26" height="86" rx="5" fill="{accent}" opacity="0.62"/>
      <rect x="76" y="64" width="26" height="74" rx="5" fill="{accent2}" opacity="0.65"/>
      <rect x="114" y="30" width="26" height="108" rx="5" fill="{accent}" opacity="0.85"/>
      <rect x="152" y="42" width="26" height="96" rx="5" fill="{accent2}" opacity="0.8"/>
      <rect x="190" y="14" width="26" height="124" rx="5" fill="{CYAN}" opacity="0.95"/>
      <rect x="228" y="24" width="26" height="114" rx="5" fill="{SKY}" opacity="0.9"/>
    </g>
    <path d="M 35 122 L 73 98 L 111 110 L 149 76 L 187 88 L 225 60 L 263 70" fill="none" stroke="{TEXT_MAIN}" stroke-width="2.2" stroke-linecap="round"/>
    <circle cx="225" cy="60" r="5.5" fill="{CYAN}"><animate attributeName="r" values="4;7.5;4" dur="2s" repeatCount="indefinite"/></circle>
    <line x1="18" y1="208" x2="284" y2="208" stroke="{BORDER}"/>
    <text x="18" y="234" class="{uid}-mono" font-size="11.5" fill="{TEXT_MUTED}">REAL-TIME · SCALABLE API</text>
"""

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 340" width="1100" height="340" role="img" aria-label="{esc(title)} — {esc(line1)}">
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

  <rect width="1100" height="340" rx="20" fill="url(#{uid}-bg)"/>
  <rect width="1100" height="340" rx="20" fill="url(#{uid}-glow)"/>
  <rect x="1" y="1" width="1098" height="338" rx="19" fill="none" stroke="url(#{uid}-border)" stroke-width="1.4"/>

  <g transform="translate(40, 40)">
    <text x="0" y="15" class="{uid}-mono" font-size="13" letter-spacing="2.4" fill="{accent}">{esc(index_tag)}   ·   <tspan fill="{TEXT_MUTED}">{esc(category)}</tspan></text>
    <text x="0" y="62" class="{uid}-serif" font-size="38" fill="{TEXT_MAIN}">{esc(title)}</text>
    <text x="0" y="102" class="{uid}-sans" font-size="17.5" fill="{TEXT_BODY}">{esc(line1)}</text>
    <text x="0" y="128" class="{uid}-sans" font-size="17.5" fill="{TEXT_MUTED}">{esc(line2)}</text>

    <g transform="translate(0, 150)">{hl_block}
    </g>

    <g transform="translate(0, 236)">
      {pills_block}
    </g>
  </g>

  <g transform="translate(760, 41)">{motif}
  </g>
</svg>
"""
    write_svg(filename, svg)


def make_more_projects():
    projects = [
        ("RAG-Chatbot", "Streaming AI Q&A over docs", "MERN · Groq · Jina AI", "mydocchat.vercel.app"),
        ("StudyFlow AI", "AI study planner & scheduler", "TypeScript · MERN", "studyflow-ai-three.vercel.app"),
        ("SMIT Bootcamp LMS", "Cohorts, tasks & attendance", "MERN · React", "smit-bootcamp-lms-seven.vercel.app"),
        ("Liquid Reveal", "Zero-dependency WebGL hero", "WebGL · JavaScript", "liquid-reveal.vercel.app"),
        ("Social Media Platform", "Real-time feed & Docker API", "TypeScript · Express", "github.com/Qaziaaaa"),
        ("Hotel Booking System", "Dynamic pricing & bookings", "MERN · PostgreSQL", "github.com/Qaziaaaa"),
    ]
    cards = []
    for i, (name, desc, stack, link) in enumerate(projects):
        col = i % 3
        row = i // 3
        x = 32 + col * 352
        y = 32 + row * 136
        accent = CYAN if i % 2 == 0 else INDIGO
        cards.append(f"""
  <g transform="translate({x}, {y})">
    <rect width="332" height="118" rx="14" fill="{BG_MID}" fill-opacity="0.9" stroke="{accent}" stroke-opacity="0.32"/>
    <circle cx="22" cy="28" r="4" fill="{accent}"/>
    <text x="36" y="33" class="mp-sans" font-size="18" font-weight="700" fill="{TEXT_MAIN}">{esc(name)}</text>
    <text x="22" y="62" class="mp-sans" font-size="14.5" fill="{TEXT_BODY}">{esc(desc)}</text>
    <text x="22" y="94" class="mp-mono" font-size="12.5" fill="{accent}">{esc(stack)}</text>
  </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 318" width="1100" height="318" role="img" aria-label="Additional Shipped Projects">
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
  <rect width="1100" height="318" rx="20" fill="url(#mp-bg)"/>
  <rect x="1" y="1" width="1098" height="316" rx="19" fill="none" stroke="{BORDER}" stroke-width="1.4"/>
  {"".join(cards)}
</svg>
"""
    write_svg("more-projects.svg", svg)


def make_toolkit_grid():
    categories = [
        ("01 · LANGUAGES", CYAN, ["TypeScript", "JavaScript", "Python", "HTML5", "CSS3"]),
        ("02 · FRONTEND", SKY, ["React 19", "Next.js", "Vite", "Tailwind CSS", "GSAP"]),
        ("03 · BACKEND", CYAN, ["Node.js", "Express.js", "REST APIs", "WebSockets", "JWT"]),
        ("04 · AGENTIC AI", INDIGO, ["LangGraph", "LangChain", "LangSmith", "RAG", "Groq", "Gemini"]),
        ("05 · DATA & CLOUD", SKY, ["MongoDB", "PostgreSQL", "Supabase", "Redis", "Prisma"]),
        ("06 · DEVOPS", INDIGO, ["Docker", "Vercel", "Git & GitHub", "Streamlit", "Postman"]),
    ]
    cards = []
    for idx, (cat, color, items) in enumerate(categories):
        col = idx % 3
        row = idx // 3
        x = 32 + col * 352
        y = 30 + row * 158
        pills = []
        px, py = 18, 52
        for item in items:
            w = max(72, int(len(item) * 8.6 + 24))
            if px + w > 316:
                px = 18
                py += 38
            pills.append(
                f'<rect x="{px}" y="{py}" width="{w}" height="28" rx="14" fill="{color}" fill-opacity="0.13" stroke="{color}" stroke-opacity="0.42"/>'
                f'<text x="{px + w / 2:.1f}" y="{py + 19}" text-anchor="middle" class="tk-mono" font-size="12.5" fill="{TEXT_BODY}">{esc(item)}</text>'
            )
            px += w + 8
        cards.append(f"""
  <g transform="translate({x}, {y})">
    <rect width="332" height="140" rx="15" fill="{BG_MID}" fill-opacity="0.9" stroke="{color}" stroke-opacity="0.34"/>
    <circle cx="20" cy="26" r="4" fill="{color}"/>
    <text x="34" y="31" class="tk-mono" font-size="13" letter-spacing="1.8" fill="{color}">{esc(cat)}</text>
    {"".join(pills)}
  </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 356" width="1100" height="356" role="img" aria-label="Technology and Agentic AI Toolkit">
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
  <rect width="1100" height="356" rx="20" fill="url(#tk-bg)"/>
  <rect width="1100" height="356" rx="20" fill="url(#tk-grid)"/>
  <rect x="1" y="1" width="1098" height="354" rx="19" fill="none" stroke="{BORDER}" stroke-width="1.4"/>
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

    # Compute longest streak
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

    # Level colors matching Cyber-Slate + Cyan palette
    level_colors = {
        "NONE": "#111C30",
        "FIRST_QUARTILE": "#164E63",
        "SECOND_QUARTILE": "#0891B2",
        "THIRD_QUARTILE": "#06B6D4",
        "FOURTH_QUARTILE": "#22D3EE",
    }

    # Build grid cells & month labels
    gx0, gy0 = 74, 198
    cell, gap = 14, 4
    step = cell + gap  # 18px per col/row

    cells_svg = []
    months_svg = []
    seen_months = set()
    snake_points = []

    for wi, w in enumerate(weeks):
        x = gx0 + wi * step
        # Month label on first day of week
        first_day_dt = datetime.date.fromisoformat(w["contributionDays"][0]["date"])
        ym = (first_day_dt.year, first_day_dt.month)
        if ym not in seen_months and wi < len(weeks) - 1:
            seen_months.add(ym)
            months_svg.append(f'<text x="{x}" y="{gy0 - 12}">{first_day_dt.strftime("%b")}</text>')

        # Serpentine snake path through every week
        col_indices = range(len(w["contributionDays"])) if wi % 2 == 0 else range(len(w["contributionDays"]) - 1, -1, -1)
        for di in col_indices:
            d = w["contributionDays"][di]
            y = gy0 + di * step
            cx = x + cell / 2
            cy = y + cell / 2
            snake_points.append((cx, cy))

        for di, d in enumerate(w["contributionDays"]):
            y = gy0 + di * step
            fill = level_colors.get(d["contributionLevel"], "#111C30")
            delay = round((wi * 0.015) + (di * 0.01), 2)
            cells_svg.append(
                f'<rect class="hm-c" x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.5" fill="{fill}" style="animation-delay:{delay}s"/>'
            )

    # Build smooth SVG path for the glowing snake gliding across the contribution grid
    path_d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in snake_points)
    # Build 6 trailing snake segments with staggered begin offsets
    snake_segments = []
    seg_specs = [
        (0.0, 6.2, "#F8FAFC", 1.0),
        (-0.08, 5.6, CYAN, 0.95),
        (-0.16, 5.0, CYAN, 0.8),
        (-0.24, 4.4, SKY, 0.65),
        (-0.32, 3.8, INDIGO, 0.5),
        (-0.40, 3.2, INDIGO, 0.35),
    ]
    for offset, radius, color, op in seg_specs:
        snake_segments.append(
            f'<circle r="{radius}" fill="{color}" opacity="{op}" filter="url(#hm-glow)">'
            f'<animateMotion dur="26s" begin="{offset}s" repeatCount="indefinite" path="{path_d}"/>'
            f'</circle>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 416" width="1100" height="416" role="img" aria-label="GitHub contributions for Qaziaaaa: {total} contributions, {active_days} active days, {longest} day longest streak">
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
    .hm-c {{ transform-box: fill-box; transform-origin: center; animation: hm-in 0.7s cubic-bezier(.34,1.56,.64,1) both; }}
    @keyframes hm-in {{ from {{ opacity: 0; transform: scale(0.25); }} to {{ opacity: 1; transform: none; }} }}
    @media (prefers-reduced-motion: reduce) {{ .hm-c {{ animation: none; }} .hm-motion {{ display: none; }} }}
  </style>

  <rect width="1100" height="416" rx="20" fill="url(#hm-bg)"/>
  <rect width="1100" height="416" rx="20" fill="url(#hm-light)"/>
  <rect x="1" y="1" width="1098" height="414" rx="19" fill="none" stroke="{CYAN}" stroke-opacity="0.28" stroke-width="1.3"/>

  <!-- Header & Real Metrics -->
  <text class="hm-mono" x="40" y="48" font-size="13" letter-spacing="2.6" fill="{CYAN}">COMMIT LOG · REAL GITHUB ACTIVITY</text>
  <text class="hm-serif" x="38" y="92" font-size="30" fill="{TEXT_MAIN}">A year of shipping, <tspan font-style="italic" fill="{CYAN}">one commit</tspan> at a time.</text>
  <text class="hm-mono" x="40" y="122" font-size="13" fill="{TEXT_MUTED}">{repos_count} repositories · {prs_count} pull requests · {range_str}</text>

  <g transform="translate(546, 42)">
    <text class="hm-mono" font-size="11.5" letter-spacing="1.8" fill="{CYAN}">CONTRIBUTIONS</text>
    <text class="hm-serif" y="46" font-size="40" fill="{TEXT_MAIN}">{total:,}</text>
    <text class="hm-mono" y="68" font-size="11.5" fill="{TEXT_MUTED}">past 12 months</text>
  </g>
  <g transform="translate(706, 42)">
    <text class="hm-mono" font-size="11.5" letter-spacing="1.8" fill="{CYAN}">ACTIVE DAYS</text>
    <text class="hm-serif" y="46" font-size="40" fill="{TEXT_MAIN}">{active_days}</text>
    <text class="hm-mono" y="68" font-size="11.5" fill="{TEXT_MUTED}">of {len(all_days)} days</text>
  </g>
  <g transform="translate(848, 42)">
    <text class="hm-mono" font-size="11.5" letter-spacing="1.8" fill="{INDIGO}">BEST STREAK</text>
    <text class="hm-serif" y="46" font-size="40" fill="{TEXT_MAIN}">{longest}</text>
    <text class="hm-mono" y="68" font-size="11.5" fill="{TEXT_MUTED}">consecutive days</text>
  </g>
  <g transform="translate(976, 42)">
    <text class="hm-mono" font-size="11.5" letter-spacing="1.8" fill="{INDIGO}">BUSIEST DAY</text>
    <text class="hm-serif" y="46" font-size="40" fill="{TEXT_MAIN}">{busiest['contributionCount']}</text>
    <text class="hm-mono" y="68" font-size="11.5" fill="{TEXT_MUTED}">{busiest_date}</text>
  </g>

  <line x1="40" y1="150" x2="1060" y2="150" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- Month & Day Labels -->
  <g class="hm-mono" font-size="12" fill="{TEXT_MUTED}">
    {"".join(months_svg)}
  </g>
  <g class="hm-mono" font-size="11.5" fill="{TEXT_MUTED}" text-anchor="end">
    <text x="62" y="{gy0 + 1 * step + 11}">Mon</text>
    <text x="62" y="{gy0 + 3 * step + 11}">Wed</text>
    <text x="62" y="{gy0 + 5 * step + 11}">Fri</text>
  </g>

  <!-- Heatmap Grid -->
  <g>
    {"".join(cells_svg)}
  </g>

  <!-- Animated Glowing Snake -->
  <g class="hm-motion">
    {"".join(snake_segments)}
  </g>

  <!-- Legend -->
  <g transform="translate(40, 366)">
    <text x="0" y="12" class="hm-mono" font-size="12" fill="{TEXT_MUTED}">LIVE SNAPSHOT · @Qaziaaaa</text>
    <g transform="translate(816, 0)">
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
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 374" width="1100" height="374" role="img" aria-label="Experience, Leadership and Certifications">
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

  <rect width="1100" height="374" rx="20" fill="url(#ex-bg)"/>
  <rect x="1" y="1" width="1098" height="372" rx="19" fill="none" stroke="{BORDER}" stroke-width="1.4"/>

  <!-- Left: Experience -->
  <g transform="translate(38, 36)">
    <text x="0" y="14" class="ex-mono" font-size="13.5" letter-spacing="2.2" fill="{CYAN}">EXPERIENCE &amp; LEADERSHIP</text>
    <line x1="10" y1="42" x2="10" y2="288" stroke="{BORDER}" stroke-width="2"/>

    <g transform="translate(0, 42)">
      <circle cx="10" cy="9" r="5.5" fill="{CYAN}"/>
      <text x="30" y="14" class="ex-sans" font-size="18.5" font-weight="700" fill="{TEXT_MAIN}">Full-Stack Engineer &amp; Team Lead</text>
      <text x="30" y="38" class="ex-mono" font-size="13.5" fill="{TEXT_MUTED}">Saylani Tech Labs · Jul 2026 – Present</text>
    </g>

    <g transform="translate(0, 108)">
      <circle cx="10" cy="9" r="5.5" fill="{INDIGO}"/>
      <text x="30" y="14" class="ex-sans" font-size="18.5" font-weight="700" fill="{TEXT_MAIN}">MERN Stack Team Lead</text>
      <text x="30" y="38" class="ex-mono" font-size="13.5" fill="{TEXT_MUTED}">Ads Results 24/7 · May 2026 – Present</text>
    </g>

    <g transform="translate(0, 174)">
      <circle cx="10" cy="9" r="5.5" fill="{SKY}"/>
      <text x="30" y="14" class="ex-sans" font-size="18.5" font-weight="700" fill="{TEXT_MAIN}">Core Team Member (CSS Portal)</text>
      <text x="30" y="38" class="ex-mono" font-size="13.5" fill="{TEXT_MUTED}">Computing Students Society, UOP · Feb 2026 – Present</text>
    </g>

    <g transform="translate(0, 240)">
      <circle cx="10" cy="9" r="5.5" fill="{CYAN}"/>
      <text x="30" y="14" class="ex-sans" font-size="18.5" font-weight="700" fill="{TEXT_MAIN}">Freelance Web Developer</text>
      <text x="30" y="38" class="ex-mono" font-size="13.5" fill="{TEXT_MUTED}">Digital Dream Web &amp; Graphic · Jan 2025 – Present</text>
    </g>
  </g>

  <line x1="560" y1="36" x2="560" y2="338" stroke="{BORDER}" stroke-width="1.3"/>

  <!-- Right: Education & Certifications -->
  <g transform="translate(592, 36)">
    <text x="0" y="14" class="ex-mono" font-size="13.5" letter-spacing="2.2" fill="{INDIGO}">EDUCATION &amp; CERTIFICATIONS</text>

    <rect x="0" y="34" width="470" height="68" rx="14" fill="{BG_MID}" stroke="{CYAN}" stroke-opacity="0.38"/>
    <text x="18" y="62" class="ex-sans" font-size="17.5" font-weight="700" fill="{TEXT_MAIN}">BS Software Engineering</text>
    <text x="18" y="86" class="ex-mono" font-size="13" fill="{TEXT_MUTED}">University of Peshawar · 2024 – 2028</text>

    <rect x="0" y="116" width="228" height="82" rx="14" fill="{BG_MID}" stroke="{BORDER}"/>
    <text x="16" y="146" class="ex-sans" font-size="16" font-weight="700" fill="{TEXT_MAIN}">Google AI Essentials</text>
    <text x="16" y="172" class="ex-mono" font-size="13" fill="{CYAN}">Google · 2026</text>

    <rect x="242" y="116" width="228" height="82" rx="14" fill="{BG_MID}" stroke="{BORDER}"/>
    <text x="258" y="146" class="ex-sans" font-size="16" font-weight="700" fill="{TEXT_MAIN}">Prompt Engineering</text>
    <text x="258" y="172" class="ex-mono" font-size="13" fill="{CYAN}">Google · 2026</text>

    <rect x="0" y="212" width="228" height="82" rx="14" fill="{BG_MID}" stroke="{BORDER}"/>
    <text x="16" y="242" class="ex-sans" font-size="16" font-weight="700" fill="{TEXT_MAIN}">Web &amp; Mobile Dev</text>
    <text x="16" y="268" class="ex-mono" font-size="13" fill="{SKY}">Saylani SMIT · 2024–26</text>

    <rect x="242" y="212" width="228" height="82" rx="14" fill="{BG_MID}" stroke="{BORDER}"/>
    <text x="258" y="242" class="ex-sans" font-size="16" font-weight="700" fill="{TEXT_MAIN}">Intro to ML</text>
    <text x="258" y="268" class="ex-mono" font-size="13" fill="{INDIGO}">Kaggle · 2026</text>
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
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 224" width="1100" height="224" role="img" aria-label="Qazi Farhan Ahmad — Engineering web platforms and agentic AI systems that ship.">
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

  <rect width="1100" height="224" rx="20" fill="url(#sig-bg)"/>
  <rect width="1100" height="224" rx="20" fill="url(#sig-glow)"/>
  <rect x="1" y="1" width="1098" height="222" rx="19" fill="none" stroke="{BORDER}" stroke-width="1.4"/>

  <g opacity="0.9">
    {spark_nodes}
  </g>

  <text class="sig-serif sig-name" x="550" y="106" text-anchor="middle" font-size="64" font-style="italic" font-weight="400" letter-spacing="-0.5">Qazi Farhan Ahmad</text>
  <path class="sig-rule" d="M180 136 H920" stroke="url(#sig-line)" stroke-width="1.4"/>
  <text class="sig-mono sig-in" x="550" y="176" text-anchor="middle" font-size="14.5" letter-spacing="2.4" fill="{TEXT_BODY}">ENGINEERING WEB PLATFORMS &amp; AGENTIC AI SYSTEMS THAT SHIP.</text>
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
        "Official Computing Students Society portal at University of Peshawar —",
        "managing events, galleries, alumni records, and certificate verification.",
        [("Live in Production", "cssuop.org"), ("Full Frontend Lead", "Wireframe to Deploy"), ("Community Scale", "Events & Certificates")],
        ["React 19", "TypeScript", "Tailwind CSS"],
        CYAN, SKY, "portal",
    )
    make_project_card(
        "project-rsg-pakistan.svg", "p2", "02", "FLAGSHIP WEB PLATFORM",
        "RSG Pakistan",
        "Full-scale web platform engineered with clean TypeScript architecture,",
        "interactive user flows, and high-polish responsive deployment.",
        [("Live in Production", "rsg-pakistan.vercel.app"), ("Modern Stack", "TypeScript + Next.js"), ("High Polish UI", "Fast & Responsive")],
        ["TypeScript", "Next.js", "Tailwind CSS"],
        SKY, CYAN, "portal",
    )
    make_project_card(
        "project-medical-ai.svg", "p3", "03", "AI-POWERED SAAS",
        "Medical AI SaaS",
        "Healthcare practice management platform combining patient records,",
        "AI-powered diagnostic assistance, analytics dashboards, and RBAC.",
        [("AI Diagnostics", "Clinical Assistance"), ("Analytics Suite", "Live Dashboards"), ("Secure Auth", "Role-Based Access")],
        ["React", "Node.js", "MongoDB", "AI"],
        INDIGO, CYAN, "analytics",
    )
    make_project_card(
        "project-support-agent.svg", "p4", "04", "AGENTIC AI SYSTEM",
        "AI Customer Support Agent",
        "Autonomous multi-step customer support agent built with stateful graphs,",
        "tool-calling workflows, full LangSmith tracing, and Streamlit UI.",
        [("Stateful Agent", "LangGraph Flows"), ("Observable", "LangSmith Tracing"), ("Multi-Step Tools", "Auto Routing")],
        ["LangGraph", "LangChain", "Python", "Streamlit"],
        INDIGO, SKY, "agent",
    )
    make_project_card(
        "project-policy-analyst.svg", "p5", "05", "AGENTIC AI ANALYTICS",
        "Pakistan Policy Impact Analyst",
        "AI-driven policy analysis system evaluating socio-economic and legislative",
        "impacts across Pakistan with structured, evidence-backed reasoning.",
        [("Policy Reasoning", "Structured Insights"), ("Domain Focused", "Pakistan Policy"), ("AI Pipeline", "Python Engine")],
        ["Python", "Agentic AI", "LLM Pipelines"],
        SKY, INDIGO, "agent",
    )
    make_project_card(
        "project-ai-planner.svg", "p6", "06", "AI PRODUCTIVITY TOOL",
        "AI Project Planner",
        "Intelligent planning workspace converting rough product ideas into",
        "structured roadmaps, visual dependency graphs, and smart schedules.",
        [("Idea to Roadmap", "Groq LLM Powered"), ("Visual Flows", "ReactFlow Canvas"), ("Live Web App", "Instant Planning")],
        ["TypeScript", "ReactFlow", "Groq LLM", "Vite"],
        CYAN, INDIGO, "agent",
    )
    make_project_card(
        "project-nova-ecommerce.svg", "p7", "07", "FULL-STACK COMMERCE",
        "NOVA — E-Commerce System",
        "Production-grade MERN e-commerce platform with OTP authentication,",
        "Stripe payments, admin analytics, and hardened security architecture.",
        [("Stripe Checkout", "Full Payment Flow"), ("Admin Analytics", "Orders & Inventory"), ("Hardened Auth", "OTP · JWT · CSRF")],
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
