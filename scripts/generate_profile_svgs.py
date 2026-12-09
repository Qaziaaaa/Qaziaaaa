#!/usr/bin/env python3
"""Generate cohesive, animated editorial SVG assets for Qaziaaaa's GitHub profile README."""

import os
import html
import xml.etree.ElementTree as ET

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "profile")
os.makedirs(OUT_DIR, exist_ok=True)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def make_title(filename: str, num: str, kicker: str, prefix: str, accent: str, right_label: str, uid: str):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 116" width="1200" height="116" role="img" aria-label="{esc(num)} {esc(kicker)}: {esc(prefix)}{esc(accent)}">
  <defs>
    <linearGradient id="{uid}-line" gradientUnits="userSpaceOnUse" x1="36" y1="0" x2="1164" y2="0">
      <stop offset="0" stop-color="#22D3EE"/>
      <stop offset="0.55" stop-color="#7C3AED"/>
      <stop offset="1" stop-color="#7C3AED" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{uid}-sheen" gradientUnits="userSpaceOnUse" x1="-300" y1="0" x2="0" y2="0">
      <stop offset="0" stop-color="#22D3EE"/>
      <stop offset="0.5" stop-color="#F8FAFC"/>
      <stop offset="1" stop-color="#38BDF8"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1500 0;1500 0" keyTimes="0;0.42;1" dur="6.5s" begin="1s" repeatCount="indefinite"/>
    </linearGradient>
    <radialGradient id="{uid}-pulse">
      <stop offset="0" stop-color="#F8FAFC"/>
      <stop offset="0.45" stop-color="#22D3EE" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#7C3AED" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .{uid}-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .{uid}-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .{uid}-in {{ animation: {uid}-in 0.9s cubic-bezier(.16,1,.3,1) both; }}
    .{uid}-d2 {{ animation-delay: 0.16s; }}
    .{uid}-d3 {{ animation-delay: 0.34s; }}
    .{uid}-draw {{ stroke-dasharray: 1200; stroke-dashoffset: 1200; animation: {uid}-draw 1.6s cubic-bezier(.65,0,.35,1) 0.35s forwards; }}
    @keyframes {uid}-in {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes {uid}-draw {{ to {{ stroke-dashoffset: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .{uid}-in {{ animation: none; }} .{uid}-draw {{ animation: none; stroke-dashoffset: 0; }} }}
  </style>
  <g class="{uid}-in">
    <text class="{uid}-mono" x="36" y="30" font-size="12" letter-spacing="3" fill="#94A3B8"><tspan fill="#22D3EE" font-weight="700">{esc(num)}</tspan>   {esc(kicker)}</text>
  </g>
  <g class="{uid}-in {uid}-d2">
    <text class="{uid}-serif" x="34" y="80" font-size="42" font-weight="400" letter-spacing="-0.8" fill="#F8FAFC">{esc(prefix)}<tspan font-style="italic" fill="url(#{uid}-sheen)">{esc(accent)}</tspan></text>
  </g>
  <g class="{uid}-in {uid}-d3">
    <text class="{uid}-mono" x="1164" y="30" text-anchor="end" font-size="11" letter-spacing="2.4" fill="#64748B">{esc(right_label)}</text>
  </g>
  <path class="{uid}-draw" d="M36 102 H1164" stroke="url(#{uid}-line)" stroke-width="1.2"/>
  <circle cx="36" cy="102" r="7" fill="url(#{uid}-pulse)" opacity="0">
    <animate attributeName="cx" values="36;1164" dur="5.8s" begin="1.8s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".45 0 .55 1"/>
    <animate attributeName="opacity" values="0;1;0" keyTimes="0;0.15;1" dur="5.8s" begin="1.8s" repeatCount="indefinite"/>
  </circle>
</svg>
"""
    write_svg(filename, svg)


def make_about_card():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-label="About Qazi Farhan Ahmad — Web and Agentic AI Engineer">
  <defs>
    <linearGradient id="ab-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#020617"/>
      <stop offset="1" stop-color="#0F172A"/>
    </linearGradient>
    <radialGradient id="ab-glow" cx="84%" cy="18%" r="65%">
      <stop offset="0" stop-color="#7C3AED" stop-opacity="0.28"/>
      <stop offset="0.5" stop-color="#22D3EE" stop-opacity="0.10"/>
      <stop offset="1" stop-color="#020617" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ab-border" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#22D3EE" stop-opacity="0.55"/>
      <stop offset="0.5" stop-color="#7C3AED" stop-opacity="0.45"/>
      <stop offset="1" stop-color="#10B981" stop-opacity="0.55"/>
    </linearGradient>
    <pattern id="ab-grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#22D3EE" stroke-width="0.5" opacity="0.06"/>
    </pattern>
  </defs>
  <style>
    .ab-sans { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }
    .ab-mono { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }
    .ab-serif { font-family: Georgia, "Iowan Old Style", "Palatino Linotype", serif; }
  </style>

  <rect width="1200" height="320" rx="20" fill="url(#ab-bg)"/>
  <rect width="1200" height="320" rx="20" fill="url(#ab-grid)"/>
  <rect width="1200" height="320" rx="20" fill="url(#ab-glow)"/>
  <rect x="1" y="1" width="1198" height="318" rx="19" fill="none" stroke="url(#ab-border)" stroke-width="1.4"/>

  <!-- Left Column: Narrative -->
  <g transform="translate(44, 44)">
    <circle cx="6" cy="8" r="4.5" fill="#10B981">
      <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="20" y="12" class="ab-mono" font-size="11.5" letter-spacing="2.2" fill="#10B981">WEB &amp; AGENTIC AI ENGINEER · PESHAWAR, PAKISTAN</text>

    <text x="0" y="56" class="ab-serif" font-size="28" fill="#F8FAFC">Engineering clean web platforms</text>
    <text x="0" y="90" class="ab-serif" font-size="28" fill="#22D3EE" font-style="italic">&amp; autonomous agentic AI systems.</text>

    <text x="0" y="134" class="ab-sans" font-size="15.5" fill="#CBD5E1">I think like a systems-minded web engineer — turning real requirements into</text>
    <text x="0" y="158" class="ab-sans" font-size="15.5" fill="#CBD5E1">fast, reliable full-stack applications and multi-step AI agents that actually ship.</text>
    <text x="0" y="190" class="ab-sans" font-size="15" fill="#94A3B8">Currently leading engineering teams at <tspan fill="#F8FAFC" font-weight="600">Saylani Tech Labs</tspan> &amp; <tspan fill="#F8FAFC" font-weight="600">Ads Results 24/7</tspan>,</text>
    <text x="0" y="214" class="ab-sans" font-size="15" fill="#94A3B8">and pursuing <tspan fill="#F8FAFC" font-weight="600">BS Software Engineering</tspan> at the University of Peshawar.</text>
  </g>

  <!-- Vertical divider -->
  <line x1="716" y1="36" x2="716" y2="284" stroke="#1E293B" stroke-width="1.2"/>

  <!-- Right Column: Two Focus Pillars -->
  <g transform="translate(748, 36)">
    <!-- Pillar 1 -->
    <rect x="0" y="0" width="412" height="114" rx="14" fill="#0B1120" fill-opacity="0.82" stroke="#22D3EE" stroke-opacity="0.35"/>
    <circle cx="22" cy="28" r="4" fill="#22D3EE">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="36" y="32" class="ab-mono" font-size="11.5" letter-spacing="1.8" fill="#22D3EE">01 · WEB ENGINEERING</text>
    <text x="20" y="62" class="ab-sans" font-size="16" font-weight="700" fill="#F8FAFC">Production Full-Stack Products</text>
    <text x="20" y="86" class="ab-sans" font-size="13.5" fill="#94A3B8">Next.js · React · TypeScript · MERN · PostgreSQL</text>

    <!-- Pillar 2 -->
    <rect x="0" y="132" width="412" height="114" rx="14" fill="#0B1120" fill-opacity="0.82" stroke="#A78BFA" stroke-opacity="0.4"/>
    <circle cx="22" cy="160" r="4" fill="#A78BFA">
      <animate attributeName="opacity" values="0.25;1;0.25" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="36" y="164" class="ab-mono" font-size="11.5" letter-spacing="1.8" fill="#A78BFA">02 · AGENTIC AI SYSTEMS</text>
    <text x="20" y="194" class="ab-sans" font-size="16" font-weight="700" fill="#F8FAFC">Autonomous Agents &amp; RAG Pipelines</text>
    <text x="20" y="218" class="ab-sans" font-size="13.5" fill="#94A3B8">LangGraph · LangChain · Groq · Gemini · Tool Use</text>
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
    # Render highlights (3 mini metric/feature blocks)
    hl_svg = []
    for i, (h_top, h_bot) in enumerate(highlights):
        x = i * 238
        hl_svg.append(f"""
      <g transform="translate({x}, 0)">
        <rect width="224" height="58" rx="10" fill="#0B1120" fill-opacity="0.88" stroke="{accent}" stroke-opacity="0.28"/>
        <text x="14" y="25" class="{uid}-sans" font-size="14.5" font-weight="700" fill="#F8FAFC">{esc(h_top)}</text>
        <text x="14" y="45" class="{uid}-mono" font-size="11" fill="#94A3B8">{esc(h_bot)}</text>
      </g>""")
    hl_block = "".join(hl_svg)

    # Render stack pills
    pill_svg = []
    px = 0
    for tag in tags:
        w = max(68, len(tag) * 8 + 26)
        pill_svg.append(
            f'<rect x="{px}" y="0" width="{w}" height="26" rx="13" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.4"/>'
            f'<text x="{px + w / 2:.1f}" y="17" text-anchor="middle" class="{uid}-mono" font-size="11.5" fill="#E2E8F0">{esc(tag)}</text>'
        )
        px += w + 10
    pills_block = "\n      ".join(pill_svg)

    # Right-side animated visual motif (320x240 area at x=836, y=38)
    if motif_type == "portal":
        motif = f"""
    <rect x="0" y="0" width="316" height="236" rx="14" fill="#070D1A" stroke="{accent}" stroke-opacity="0.35"/>
    <rect x="0" y="0" width="316" height="30" rx="14" fill="#0F172A"/>
    <circle cx="18" cy="15" r="4" fill="#EF4444"/><circle cx="32" cy="15" r="4" fill="#F59E0B"/><circle cx="46" cy="15" r="4" fill="#10B981"/>
    <rect x="74" y="9" width="168" height="12" rx="6" fill="#1E293B"/>
    <rect x="18" y="46" width="280" height="54" rx="10" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.45"/>
    <rect x="30" y="60" width="140" height="10" rx="5" fill="#F8FAFC" opacity="0.85"/>
    <rect x="30" y="78" width="210" height="7" rx="3.5" fill="#94A3B8" opacity="0.6"/>
    <rect x="18" y="114" width="132" height="52" rx="10" fill="#0F172A" stroke="#1E293B"/>
    <rect x="166" y="114" width="132" height="52" rx="10" fill="#0F172A" stroke="#1E293B"/>
    <rect x="30" y="128" width="70" height="8" rx="4" fill="{accent}" opacity="0.8"/>
    <rect x="30" y="144" width="96" height="6" rx="3" fill="#64748B"/>
    <rect x="178" y="128" width="76" height="8" rx="4" fill="{accent2}" opacity="0.8"/>
    <rect x="178" y="144" width="96" height="6" rx="3" fill="#64748B"/>
    <rect x="18" y="180" width="280" height="40" rx="10" fill="#0F172A" stroke="{accent}" stroke-opacity="0.25"/>
    <circle cx="38" cy="200" r="6" fill="#10B981"><animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/></circle>
    <text x="54" y="204" class="{uid}-mono" font-size="11" fill="#CBD5E1">LIVE · PRODUCTION DEPLOYED</text>
"""
    elif motif_type == "agent":
        motif = f"""
    <rect x="0" y="0" width="316" height="236" rx="14" fill="#070D1A" stroke="{accent}" stroke-opacity="0.35"/>
    <text x="18" y="26" class="{uid}-mono" font-size="10.5" letter-spacing="1.8" fill="{accent}">AGENT GRAPH · LIVE FLOW</text>
    <line x1="64" y1="78" x2="158" y2="78" stroke="{accent}" stroke-width="1.6" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.2s" repeatCount="indefinite"/>
    </line>
    <line x1="158" y1="78" x2="252" y2="78" stroke="{accent2}" stroke-width="1.6" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.2s" repeatCount="indefinite"/>
    </line>
    <line x1="158" y1="78" x2="158" y2="162" stroke="{accent}" stroke-width="1.6" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.4s" repeatCount="indefinite"/>
    </line>
    <line x1="158" y1="162" x2="252" y2="162" stroke="#10B981" stroke-width="1.6" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.4s" repeatCount="indefinite"/>
    </line>
    <g transform="translate(22, 54)"><rect width="84" height="48" rx="10" fill="#0F172A" stroke="{accent}"/><text x="42" y="29" text-anchor="middle" class="{uid}-mono" font-size="11" fill="#F8FAFC">INPUT</text></g>
    <g transform="translate(116, 54)"><rect width="84" height="48" rx="10" fill="#0F172A" stroke="{accent2}" stroke-width="1.6"/><text x="42" y="29" text-anchor="middle" class="{uid}-mono" font-size="11" fill="{accent}">ROUTER</text></g>
    <g transform="translate(210, 54)"><rect width="84" height="48" rx="10" fill="#0F172A" stroke="{accent}"/><text x="42" y="29" text-anchor="middle" class="{uid}-mono" font-size="11" fill="#F8FAFC">TOOLS</text></g>
    <g transform="translate(116, 138)"><rect width="84" height="48" rx="10" fill="#0F172A" stroke="{accent2}"/><text x="42" y="29" text-anchor="middle" class="{uid}-mono" font-size="11" fill="#E2E8F0">MEMORY</text></g>
    <g transform="translate(210, 138)"><rect width="84" height="48" rx="10" fill="#0F172A" stroke="#10B981"/><text x="42" y="29" text-anchor="middle" class="{uid}-mono" font-size="11" fill="#10B981">ACTION</text></g>
    <circle cx="158" cy="78" r="5" fill="{accent}"><animate attributeName="r" values="4;7;4" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0.35;1" dur="2s" repeatCount="indefinite"/></circle>
    <text x="18" y="216" class="{uid}-mono" font-size="10.5" fill="#64748B">STATEFUL · TOOL-CALLING · TRACED</text>
"""
    else:  # analytics / commerce
        motif = f"""
    <rect x="0" y="0" width="316" height="236" rx="14" fill="#070D1A" stroke="{accent}" stroke-opacity="0.35"/>
    <text x="18" y="26" class="{uid}-mono" font-size="10.5" letter-spacing="1.8" fill="{accent}">SYSTEM TELEMETRY</text>
    <g transform="translate(24, 52)">
      <rect x="0" y="70" width="28" height="60" rx="5" fill="{accent}" opacity="0.45"/>
      <rect x="40" y="48" width="28" height="82" rx="5" fill="{accent}" opacity="0.65"/>
      <rect x="80" y="60" width="28" height="70" rx="5" fill="{accent2}" opacity="0.6"/>
      <rect x="120" y="28" width="28" height="102" rx="5" fill="{accent}" opacity="0.85"/>
      <rect x="160" y="38" width="28" height="92" rx="5" fill="{accent2}" opacity="0.8"/>
      <rect x="200" y="14" width="28" height="116" rx="5" fill="#10B981" opacity="0.9"/>
      <rect x="240" y="22" width="28" height="108" rx="5" fill="{accent}" opacity="0.95"/>
    </g>
    <path d="M 38 112 L 78 90 L 118 102 L 158 70 L 198 80 L 238 56 L 278 64" fill="none" stroke="#F8FAFC" stroke-width="2" stroke-linecap="round"/>
    <circle cx="238" cy="56" r="5" fill="#10B981"><animate attributeName="r" values="4;7;4" dur="2s" repeatCount="indefinite"/></circle>
    <line x1="18" y1="192" x2="298" y2="192" stroke="#1E293B"/>
    <text x="18" y="216" class="{uid}-mono" font-size="10.5" fill="#94A3B8">REAL-TIME INSIGHTS · SCALABLE API</text>
"""

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 312" width="1200" height="312" role="img" aria-label="{esc(title)} — {esc(line1)}">
  <defs>
    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#020617"/>
      <stop offset="1" stop-color="#0F172A"/>
    </linearGradient>
    <radialGradient id="{uid}-glow" cx="88%" cy="18%" r="65%">
      <stop offset="0" stop-color="{accent}" stop-opacity="0.22"/>
      <stop offset="0.55" stop-color="{accent2}" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#020617" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{uid}-border" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{accent}" stop-opacity="0.65"/>
      <stop offset="0.5" stop-color="{accent2}" stop-opacity="0.45"/>
      <stop offset="1" stop-color="{accent}" stop-opacity="0.25"/>
    </linearGradient>
  </defs>
  <style>
    .{uid}-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .{uid}-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .{uid}-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", serif; }}
  </style>

  <rect width="1200" height="312" rx="20" fill="url(#{uid}-bg)"/>
  <rect width="1200" height="312" rx="20" fill="url(#{uid}-glow)"/>
  <rect x="1" y="1" width="1198" height="310" rx="19" fill="none" stroke="url(#{uid}-border)" stroke-width="1.3"/>

  <!-- Left Content -->
  <g transform="translate(44, 38)">
    <text x="0" y="14" class="{uid}-mono" font-size="11.5" letter-spacing="2.4" fill="{accent}">{esc(index_tag)}   ·   <tspan fill="#94A3B8">{esc(category)}</tspan></text>
    <text x="0" y="56" class="{uid}-serif" font-size="34" fill="#F8FAFC">{esc(title)}</text>
    <text x="0" y="92" class="{uid}-sans" font-size="15.5" fill="#CBD5E1">{esc(line1)}</text>
    <text x="0" y="114" class="{uid}-sans" font-size="15.5" fill="#94A3B8">{esc(line2)}</text>

    <!-- Highlights -->
    <g transform="translate(0, 136)">{hl_block}
    </g>

    <!-- Stack Pills -->
    <g transform="translate(0, 214)">
      {pills_block}
    </g>
  </g>

  <!-- Right Motif -->
  <g transform="translate(840, 38)">{motif}
  </g>
</svg>
"""
    write_svg(filename, svg)


def make_toolkit_grid():
    categories = [
        ("01 · LANGUAGES", "#22D3EE", ["TypeScript", "JavaScript", "Python", "HTML5", "CSS3"]),
        ("02 · FRONTEND", "#38BDF8", ["React 19", "Next.js", "Vite", "Tailwind CSS", "shadcn/ui", "GSAP"]),
        ("03 · BACKEND", "#10B981", ["Node.js", "Express.js", "REST APIs", "WebSockets", "JWT & RBAC"]),
        ("04 · AGENTIC AI & LLMs", "#A78BFA", ["LangGraph", "LangChain", "LangSmith", "RAG", "Groq", "Gemini", "OpenAI"]),
        ("05 · DATA & CLOUD", "#F59E0B", ["MongoDB", "PostgreSQL", "Supabase", "Redis", "Prisma", "Firebase"]),
        ("06 · DEVOPS & TOOLS", "#EC4899", ["Docker", "Vercel", "Git & GitHub", "Streamlit", "Postman"]),
    ]
    cards = []
    for idx, (cat, color, items) in enumerate(categories):
        col = idx % 3
        row = idx // 3
        x = 36 + col * 380
        y = 32 + row * 144
        pills = []
        px, py = 18, 48
        for item in items:
            w = max(62, len(item) * 7.6 + 22)
            if px + w > 346:
                px = 18
                py += 32
            pills.append(
                f'<rect x="{px:.0f}" y="{py}" width="{w:.0f}" height="24" rx="12" fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-opacity="0.38"/>'
                f'<text x="{px + w / 2:.1f}" y="{py + 16}" text-anchor="middle" class="tk-mono" font-size="11" fill="#E2E8F0">{esc(item)}</text>'
            )
            px += w + 8
        cards.append(f"""
  <g transform="translate({x}, {y})">
    <rect width="364" height="126" rx="14" fill="#0B1120" fill-opacity="0.88" stroke="{color}" stroke-opacity="0.32"/>
    <circle cx="20" cy="24" r="3.5" fill="{color}"/>
    <text x="32" y="28" class="tk-mono" font-size="11" letter-spacing="1.8" fill="{color}">{esc(cat)}</text>
    {"".join(pills)}
  </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 332" width="1200" height="332" role="img" aria-label="Technology and Agentic AI Toolkit">
  <defs>
    <linearGradient id="tk-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#020617"/>
      <stop offset="1" stop-color="#0F172A"/>
    </linearGradient>
    <pattern id="tk-grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#22D3EE" stroke-width="0.5" opacity="0.05"/>
    </pattern>
  </defs>
  <style>
    .tk-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
  </style>
  <rect width="1200" height="332" rx="20" fill="url(#tk-bg)"/>
  <rect width="1200" height="332" rx="20" fill="url(#tk-grid)"/>
  <rect x="1" y="1" width="1198" height="330" rx="19" fill="none" stroke="#1E293B" stroke-width="1.4"/>
  {"".join(cards)}
</svg>
"""
    write_svg("toolkit-grid.svg", svg)


def make_experience_certs():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="Experience, Leadership and Certifications">
  <defs>
    <linearGradient id="ex-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#020617"/>
      <stop offset="1" stop-color="#0F172A"/>
    </linearGradient>
  </defs>
  <style>
    .ex-sans { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }
    .ex-mono { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }
  </style>

  <rect width="1200" height="340" rx="20" fill="url(#ex-bg)"/>
  <rect x="1" y="1" width="1198" height="338" rx="19" fill="none" stroke="#1E293B" stroke-width="1.4"/>

  <!-- Left: Experience -->
  <g transform="translate(40, 34)">
    <text x="0" y="12" class="ex-mono" font-size="11.5" letter-spacing="2.2" fill="#22D3EE">EXPERIENCE &amp; LEADERSHIP</text>
    <line x1="10" y1="36" x2="10" y2="262" stroke="#1E293B" stroke-width="2"/>

    <g transform="translate(0, 36)">
      <circle cx="10" cy="8" r="5" fill="#22D3EE"/>
      <text x="30" y="12" class="ex-sans" font-size="16" font-weight="700" fill="#F8FAFC">Full-Stack Engineer &amp; Team Lead</text>
      <text x="30" y="32" class="ex-mono" font-size="12" fill="#94A3B8">Saylani Tech Labs · Jul 2026 – Present</text>
    </g>

    <g transform="translate(0, 96)">
      <circle cx="10" cy="8" r="5" fill="#A78BFA"/>
      <text x="30" y="12" class="ex-sans" font-size="16" font-weight="700" fill="#F8FAFC">MERN Stack Team Lead</text>
      <text x="30" y="32" class="ex-mono" font-size="12" fill="#94A3B8">Ads Results 24/7 · May 2026 – Present</text>
    </g>

    <g transform="translate(0, 156)">
      <circle cx="10" cy="8" r="5" fill="#10B981"/>
      <text x="30" y="12" class="ex-sans" font-size="16" font-weight="700" fill="#F8FAFC">Core Team Member (CSS Portal)</text>
      <text x="30" y="32" class="ex-mono" font-size="12" fill="#94A3B8">Computing Students Society, UOP · Feb 2026 – Present</text>
    </g>

    <g transform="translate(0, 216)">
      <circle cx="10" cy="8" r="5" fill="#38BDF8"/>
      <text x="30" y="12" class="ex-sans" font-size="16" font-weight="700" fill="#F8FAFC">Freelance Web Developer</text>
      <text x="30" y="32" class="ex-mono" font-size="12" fill="#94A3B8">Digital Dream Web &amp; Graphic · Jan 2025 – Present</text>
    </g>
  </g>

  <line x1="610" y1="34" x2="610" y2="306" stroke="#1E293B" stroke-width="1.2"/>

  <!-- Right: Education & Certifications -->
  <g transform="translate(646, 34)">
    <text x="0" y="12" class="ex-mono" font-size="11.5" letter-spacing="2.2" fill="#A78BFA">EDUCATION &amp; CERTIFICATIONS</text>

    <rect x="0" y="30" width="514" height="58" rx="12" fill="#0B1120" stroke="#22D3EE" stroke-opacity="0.35"/>
    <text x="16" y="54" class="ex-sans" font-size="15" font-weight="700" fill="#F8FAFC">BS Software Engineering</text>
    <text x="16" y="74" class="ex-mono" font-size="11.5" fill="#94A3B8">University of Peshawar · 2024 – 2028</text>

    <rect x="0" y="102" width="250" height="74" rx="12" fill="#0B1120" stroke="#1E293B"/>
    <text x="16" y="128" class="ex-sans" font-size="14" font-weight="700" fill="#F8FAFC">Google AI Essentials</text>
    <text x="16" y="148" class="ex-mono" font-size="11.5" fill="#22D3EE">Google · 2026</text>

    <rect x="264" y="102" width="250" height="74" rx="12" fill="#0B1120" stroke="#1E293B"/>
    <text x="280" y="128" class="ex-sans" font-size="14" font-weight="700" fill="#F8FAFC">Prompt Engineering</text>
    <text x="280" y="148" class="ex-mono" font-size="11.5" fill="#22D3EE">Google · 2026</text>

    <rect x="0" y="190" width="250" height="74" rx="12" fill="#0B1120" stroke="#1E293B"/>
    <text x="16" y="216" class="ex-sans" font-size="14" font-weight="700" fill="#F8FAFC">Web &amp; Mobile Dev (15-Mo)</text>
    <text x="16" y="236" class="ex-mono" font-size="11.5" fill="#10B981">Saylani SMIT · 2024–2026</text>

    <rect x="264" y="190" width="250" height="74" rx="12" fill="#0B1120" stroke="#1E293B"/>
    <text x="280" y="216" class="ex-sans" font-size="14" font-weight="700" fill="#F8FAFC">Intro to Machine Learning</text>
    <text x="280" y="236" class="ex-mono" font-size="11.5" fill="#A78BFA">Kaggle · 2026</text>
  </g>
</svg>
"""
    write_svg("experience-certs.svg", svg)


def make_footer_signature():
    sparks = [
        (160, 1.3, 6.2, 0.4, "#22D3EE"), (240, 1.6, 5.4, 1.2, "#A78BFA"),
        (330, 1.1, 7.1, 2.0, "#22D3EE"), (420, 1.4, 5.8, 0.7, "#10B981"),
        (510, 1.2, 6.6, 2.8, "#22D3EE"), (640, 1.7, 5.2, 1.0, "#A78BFA"),
        (730, 1.3, 6.9, 3.1, "#22D3EE"), (820, 1.5, 5.6, 0.3, "#10B981"),
        (910, 1.2, 7.3, 1.8, "#22D3EE"), (1020, 1.6, 6.0, 2.4, "#A78BFA"),
    ]
    spark_nodes = "\n    ".join(
        f'<circle cx="{cx}" cy="216" r="{r}" fill="{c}"><animate attributeName="cy" values="218;46" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0.9;0" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/></circle>'
        for cx, r, dur, beg, c in sparks
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 216" width="1200" height="216" role="img" aria-label="Qazi Farhan Ahmad — Engineering web platforms and agentic AI systems that ship.">
  <defs>
    <linearGradient id="sig-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#020617"/>
      <stop offset="1" stop-color="#0F172A"/>
    </linearGradient>
    <radialGradient id="sig-glow" cx="50%" cy="65%" r="60%">
      <stop offset="0" stop-color="#22D3EE" stop-opacity="0.18"/>
      <stop offset="0.5" stop-color="#7C3AED" stop-opacity="0.10"/>
      <stop offset="1" stop-color="#020617" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sig-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#7C3AED" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#22D3EE"/>
      <stop offset="1" stop-color="#10B981" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .sig-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", serif; }}
    .sig-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .sig-name {{
      stroke: #22D3EE; stroke-width: 1.1; fill: #F8FAFC; fill-opacity: 0;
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

  <rect width="1200" height="216" rx="20" fill="url(#sig-bg)"/>
  <rect width="1200" height="216" rx="20" fill="url(#sig-glow)"/>
  <rect x="1" y="1" width="1198" height="214" rx="19" fill="none" stroke="#1E293B" stroke-width="1.3"/>

  <g opacity="0.9">
    {spark_nodes}
  </g>

  <text class="sig-serif sig-name" x="600" y="102" text-anchor="middle" font-size="60" font-style="italic" font-weight="400" letter-spacing="-0.5">Qazi Farhan Ahmad</text>
  <path class="sig-rule" d="M220 132 H980" stroke="url(#sig-line)" stroke-width="1.2"/>
  <text class="sig-mono sig-in" x="600" y="168" text-anchor="middle" font-size="13" letter-spacing="2.4" fill="#94A3B8">ENGINEERING WEB PLATFORMS &amp; AGENTIC AI SYSTEMS THAT SHIP.</text>
</svg>
"""
    write_svg("footer-signature.svg", svg)


def write_svg(filename: str, content: str):
    path = os.path.join(OUT_DIR, filename)
    ET.fromstring(content)  # Validate XML before writing
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated {filename}")


def main():
    make_title("title-about.svg", "01", "ABOUT", "Hello, I'm ", "Qazi.", "WHO I AM", "ta")
    make_about_card()

    make_title("title-work.svg", "02", "SELECTED WORK", "Products, ", "built to ship.", "FLAGSHIP PROJECTS", "tw")
    make_project_card(
        "project-css-uop.svg", "p1", "01", "FLAGSHIP WEB PLATFORM",
        "CSS Society UOP Portal",
        "Official Computing Students Society portal at the University of Peshawar —",
        "managing events, member galleries, alumni records, and certificate verification.",
        [("Live in Production", "cssuop.org"), ("Full Frontend Ownership", "Wireframe → Deploy"), ("Community Scale", "Events & Certificates")],
        ["React 19", "TypeScript", "Tailwind CSS", "Responsive UI"],
        "#22D3EE", "#10B981", "portal",
    )
    make_project_card(
        "project-rsg-pakistan.svg", "p2", "02", "FLAGSHIP WEB PLATFORM",
        "RSG Pakistan",
        "Full-scale web platform engineered with clean TypeScript architecture,",
        "interactive sections, smooth user flows, and production Vercel deployment.",
        [("Live in Production", "rsg-pakistan.vercel.app"), ("Modern Architecture", "TypeScript + Next.js"), ("High Polish UI", "Fast & Responsive")],
        ["TypeScript", "Next.js", "Tailwind CSS", "Vercel"],
        "#10B981", "#22D3EE", "portal",
    )
    make_project_card(
        "project-medical-ai.svg", "p3", "03", "AI-POWERED SAAS",
        "Medical AI SaaS",
        "Healthcare practice management platform combining patient records,",
        "AI-powered diagnostic assistance, analytics dashboards, and role-based access.",
        [("AI Diagnostics", "Clinical Assistance"), ("Analytics Suite", "Real-Time Dashboards"), ("Secure Auth", "Role-Based Access")],
        ["React", "Node.js", "MongoDB", "AI Diagnostics"],
        "#A78BFA", "#22D3EE", "analytics",
    )
    make_project_card(
        "project-support-agent.svg", "p4", "04", "AGENTIC AI SYSTEM",
        "AI Customer Support Agent",
        "Autonomous multi-step customer support agent built with stateful graphs,",
        "tool-calling workflows, full LangSmith observability, and interactive UI.",
        [("Stateful Agent", "LangGraph Workflows"), ("Observable", "LangSmith Tracing"), ("Multi-Step Tools", "Autonomous Routing")],
        ["LangGraph", "LangChain", "LangSmith", "Python", "Streamlit"],
        "#7C3AED", "#22D3EE", "agent",
    )
    make_project_card(
        "project-policy-analyst.svg", "p5", "05", "AGENTIC AI ANALYTICS",
        "Pakistan Policy Impact Analyst",
        "AI-driven policy analysis system evaluating socio-economic and legislative",
        "impacts across Pakistan with structured, evidence-backed reasoning.",
        [("Policy Reasoning", "Structured Synthesis"), ("Domain Focused", "Pakistan Legislation"), ("Automated Pipeline", "Python AI Engine")],
        ["Python", "Agentic AI", "LLM Pipelines", "Data Analysis"],
        "#38BDF8", "#7C3AED", "agent",
    )
    make_project_card(
        "project-ai-planner.svg", "p6", "06", "AI PRODUCTIVITY TOOL",
        "AI Project Planner",
        "Intelligent planning workspace that converts rough product ideas into",
        "structured roadmaps, visual dependency graphs, and smart schedules.",
        [("Idea → Roadmap", "Groq LLM Powered"), ("Visual Flows", "ReactFlow Canvas"), ("Live Web App", "Instant Planning")],
        ["TypeScript", "ReactFlow", "Groq LLM", "Vite"],
        "#22D3EE", "#A78BFA", "agent",
    )
    make_project_card(
        "project-nova-ecommerce.svg", "p7", "07", "FULL-STACK COMMERCE",
        "NOVA — E-Commerce System",
        "Production-grade MERN e-commerce platform with OTP authentication,",
        "Stripe payments, admin analytics, and hardened security architecture.",
        [("Stripe Checkout", "End-to-End Payments"), ("Admin Analytics", "Inventory & Orders"), ("Hardened Security", "OTP · JWT · CSRF")],
        ["React 19", "TypeScript", "MongoDB", "Stripe", "Node.js"],
        "#10B981", "#7C3AED", "analytics",
    )

    make_title("title-toolkit.svg", "03", "TOOLKIT", "The stack I ", "build with.", "WEB & AGENTIC AI", "tk")
    make_toolkit_grid()

    make_title("title-activity.svg", "04", "ACTIVITY", "Shipping, ", "every week.", "GITHUB TELEMETRY", "ac")

    make_title("title-experience.svg", "05", "EXPERIENCE", "Leadership & ", "credentials.", "TRACK RECORD", "ex")
    make_experience_certs()

    make_title("title-connect.svg", "06", "CONNECT", "Let's build something ", "remarkable.", "GET IN TOUCH", "cn")
    make_footer_signature()


if __name__ == "__main__":
    main()
