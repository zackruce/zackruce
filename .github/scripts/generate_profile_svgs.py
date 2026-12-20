#!/usr/bin/env python3
"""Generate all static GitHub profile SVGs in Light (Glacial Pearl) & Dark (Obsidian) Liquid Glass."""

from __future__ import annotations

import sys
from pathlib import Path

from _svg_theme import (
    DARK,
    LIGHT,
    ThemePalette,
    crystal_emblem,
    glass_card,
    render_3d_cross_pipe,
    render_crystal_shards,
    render_pipe_cluster,
    shared_defs,
    shared_font_css,
    validate_svg_xml,
)

ASSETS_DIR = Path("assets")


def _banner_svg(p: ThemePalette) -> str:
    uid = f"bn_{p.mode}"
    w, h = 1200, 360

    # Subtle arctic prism mountain / igloo facets along lower horizon
    facets = (
        f'<polygon points="0,360 190,268 380,360" fill="{p.facet_mid}" fill-opacity="0.34" />'
        f'<polygon points="140,360 360,248 590,360" fill="{p.facet_light}" fill-opacity="0.36" />'
        f'<polygon points="620,360 850,240 1070,360" fill="{p.facet_mid}" fill-opacity="0.32" />'
        f'<polygon points="820,360 1040,256 1200,330 1200,360" fill="{p.facet_dark}" fill-opacity="0.28" />'
    )

    # Equalizer telemetry bars (16 crisp bars)
    eq_colors = [p.cobalt, p.ice, p.indigo, p.teal]
    eq_bars = []
    for i in range(16):
        bx = 44 + i * 11
        bh = 10 + (i * 7 % 15)
        bh2 = min(30, bh + 14)
        by = 326 - bh
        by2 = 326 - bh2
        dur = 1.1 + (i % 5) * 0.22
        eq_bars.append(
            f'<rect x="{bx}" y="{by}" width="5.5" height="{bh}" rx="2.75" fill="{eq_colors[i % 4]}" opacity="0.78">'
            f'<animate attributeName="height" values="{bh};{bh2};{bh}" dur="{dur:.2f}s" repeatCount="indefinite" />'
            f'<animate attributeName="y" values="{by};{by2};{by}" dur="{dur:.2f}s" repeatCount="indefinite" />'
            f'</rect>'
        )

    # Header chrome pills matching unified-looped-v2 top navbar
    cli_fill = "#ffffff" if p.mode == "light" else "#091228"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Akshat Kumar Singh (@zackruce) — Open-Source Local AI Systems, Rust Engines, Android &amp; Privacy Tools">
  <defs>
    {shared_font_css()}
    {shared_defs(p, uid, grid_step=36)}
    <linearGradient id="{uid}_horizonGlow" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p.cobalt}" stop-opacity="0" />
      <stop offset="35%" stop-color="{p.cobalt}" stop-opacity="0.55" />
      <stop offset="68%" stop-color="{p.ice}" stop-opacity="0.55" />
      <stop offset="100%" stop-color="{p.cobalt}" stop-opacity="0" />
    </linearGradient>
    <clipPath id="{uid}_clip">
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="26" />
    </clipPath>
  </defs>

  <g clip-path="url(#{uid}_clip)">
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="26" fill="url(#{uid}_bg)" />
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="url(#{uid}_grid)" />

    <!-- Ambient Liquid Glass Caustic Orbs -->
    <circle cx="240" cy="110" r="240" fill="url(#{uid}_orbA)">
      <animate attributeName="r" values="225;255;225" dur="8s" repeatCount="indefinite" />
    </circle>
    <circle cx="950" cy="195" r="260" fill="url(#{uid}_orbB)">
      <animate attributeName="r" values="240;275;240" dur="9.5s" repeatCount="indefinite" />
    </circle>
    <circle cx="620" cy="310" r="220" fill="url(#{uid}_orbC)" />

    <!-- Subtle Arctic Prism Facets -->
    {facets}
    <path d="M 40 296 Q 600 264 1160 296" fill="none" stroke="url(#{uid}_horizonGlow)" stroke-width="1.6" />
    {render_crystal_shards(p, w, h)}

    <!-- Top Floating Liquid Glass Header Capsule (unified-looped-v2 chrome) -->
{glass_card(24, 20, 1152, 46, 23, uid, p)}
{crystal_emblem(52, 43, 18, uid, p)}
    <text x="72" y="48" class="disp" font-size="14" fill="{p.ink_primary}" letter-spacing="1.4">AKSHAT</text>
    <line x1="146" y1="33" x2="146" y2="53" stroke="{p.frame_outer}" stroke-opacity="0.22" stroke-width="1" />
    <text x="160" y="47" class="mono" font-size="11" fill="{p.ink_muted}" letter-spacing="1.1">00 // GITHUB PROFILE</text>
    <text x="595" y="47" text-anchor="middle" class="mono" font-size="10.5" fill="{p.ink_muted}" letter-spacing="1.3">RUST ENGINES  ·  LOCAL AI  ·  ANDROID  ·  PRIVACY</text>

    <rect x="862" y="29" width="192" height="28" rx="14" fill="{p.pill_fill}" fill-opacity="{p.pill_op}" stroke="{p.pill_stroke}" stroke-opacity="{p.pill_stroke_op}" stroke-width="1" />
    <circle cx="880" cy="43" r="4" fill="{p.emerald}">
      <animate attributeName="opacity" values="0.35;1;0.35" dur="1.8s" repeatCount="indefinite" />
    </circle>
    <text x="893" y="47" class="monoB" font-size="10" fill="{p.ink_secondary}" letter-spacing="0.8">ONLINE · LOCAL-FIRST</text>

    <rect x="1064" y="29" width="98" height="28" rx="14" fill="{p.cobalt}" />
    <text x="1113" y="47" text-anchor="middle" class="monoB" font-size="10.5" fill="#ffffff" letter-spacing="0.8">@zackruce</text>

    <!-- Right-Edge Slim Scroll Rail Accent (unified-looped-v2 signature) -->
    <rect x="1174" y="96" width="4" height="196" rx="2" fill="{p.track_bg}" opacity="0.65" />
    <rect x="1174" y="128" width="4" height="58" rx="2" fill="{p.cobalt}">
      <animate attributeName="y" values="104;214;104" dur="7s" repeatCount="indefinite" />
    </rect>

    <!-- Left Typography & Liquid Glass CLI Sheet -->
    <text x="44" y="146" class="heroTitle" font-size="52" fill="url(#{uid}_titleGrad)">Akshat Kumar Singh</text>
    <text x="46" y="184" class="sub" font-size="18.5" fill="{p.ink_secondary}">
      Rust Engines · Local AI · Android · Local Privacy · Zero Subscriptions
    </text>

    <g transform="translate(44, 210)">
      <rect x="0" y="0" width="596" height="44" rx="16" fill="{cli_fill}" fill-opacity="{"0.88" if p.mode == "light" else "0.78"}" stroke="url(#{uid}_rim)" stroke-width="1.25" />
      <rect x="14" y="11" width="24" height="22" rx="7" fill="{p.cobalt}" fill-opacity="0.14" />
      <text x="26" y="26" text-anchor="middle" class="monoB" font-size="12" fill="{p.cobalt}">&gt;_</text>
      <text x="50" y="27" class="mono" font-size="13.5" fill="{p.ink_primary}">ship --fast --local-first --zero-bloat --ai-ready</text>
      <rect x="464" y="14" width="8" height="16" rx="1.5" fill="{p.cobalt}" class="cur" />
    </g>

    <!-- Equalizer & Verification Strip -->
    {''.join(eq_bars)}
    <text x="234" y="321" class="monoB" font-size="11" fill="{p.ink_muted}" letter-spacing="0.9">9 PUBLIC REPOS · 6 FLAGSHIP · MIT LICENSED · AGENTS.md + llms.txt READY</text>

    <!-- Right Hero: 3D Isometric Cross-Pipes Sculpture Cluster (00 // PIPE STAGE) -->
{render_pipe_cluster(955, 200, 96, p, uid)}
  </g>

  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="26" fill="none" stroke="url(#{uid}_rim)" stroke-width="1.6" />
</svg>
'''


def _highlights_svg(p: ThemePalette) -> str:
    uid = f"hl_{p.mode}"
    w, h = 1200, 146
    metrics = [
        ("01", "4.15x", "TOKEN SAVINGS", "Antigravity Guard", p.cobalt, 136),
        ("02", "1,791/s", "MCP THROUGHPUT", "FxckMcp · 0 Deps", p.teal, 144),
        ("03", "~3.9 MB", "RUST BINARY", "FxckStudio v2.2", "#ea580c" if p.mode == "light" else "#fb923c", 128),
        ("04", "~663 KiB", "AFFECTIVE VM", "Erza's Heart v2.1", "#7c3aed" if p.mode == "light" else "#c084fc", 138),
        ("05", "$0 / mo", "VOICE DICTATION", "FxckFlow Android", p.emerald, 152),
        ("06", "27,577+", "OSINT SITES", "FxckPrivicy Guard", p.teal, 146),
    ]
    cards = []
    for idx, (num, val, lbl, sub, color, bar_w) in enumerate(metrics):
        cx = 16 + idx * 196
        delay = idx * 0.22
        cards.append(
            f'  <g>\n'
            f'{glass_card(cx, 14, 184, 118, 18, uid, p, accent=color)}\n'
            f'    <text x="{cx + 16}" y="35" class="mono" font-size="9.5" fill="{p.ink_muted}" letter-spacing="1.0">{num}</text>\n'
            f'    <circle cx="{cx + 166}" cy="31" r="3.5" fill="{color}">\n'
            f'      <animate attributeName="opacity" values="0.35;1;0.35" dur="2.3s" begin="{delay:.2f}s" repeatCount="indefinite" />\n'
            f'    </circle>\n'
            f'    <text x="{cx + 16}" y="64" class="heroTitle" font-size="25" fill="{p.ink_primary}">{val}</text>\n'
            f'    <text x="{cx + 16}" y="84" class="monoB" font-size="10" fill="{color}" letter-spacing="0.9">{lbl}</text>\n'
            f'    <text x="{cx + 16}" y="101" class="sub" font-size="11" fill="{p.ink_muted}">{sub}</text>\n'
            f'    <rect x="{cx + 16}" y="112" width="152" height="5" rx="2.5" fill="{p.track_bg}" stroke="{p.track_stroke}" stroke-width="0.6" />\n'
            f'    <rect x="{cx + 16}" y="112" width="{bar_w}" height="5" rx="2.5" fill="{color}">\n'
            f'      <animate attributeName="width" values="18;{bar_w};{bar_w}" dur="2.4s" begin="{delay:.2f}s" repeatCount="1" fill="freeze" />\n'
            f'    </rect>\n'
            f'  </g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Verified Benchmarks and Highlights">
  <defs>
    {shared_font_css()}
    {shared_defs(p, uid, grid_step=28)}
    <clipPath id="{uid}_clip">
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="22" />
    </clipPath>
  </defs>
  <g clip-path="url(#{uid}_clip)">
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="22" fill="url(#{uid}_bg)" />
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="url(#{uid}_grid)" />
    <circle cx="190" cy="70" r="180" fill="url(#{uid}_orbA)" />
    <circle cx="1010" cy="70" r="190" fill="url(#{uid}_orbB)" />
{chr(10).join(cards)}
  </g>
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="22" fill="none" stroke="url(#{uid}_rim)" stroke-width="1.4" />
</svg>
'''


def _card_shell(
    p: ThemePalette,
    uid: str,
    aria: str,
    eyebrow: str,
    title: str,
    sub: str,
    badge: str,
    accent: str,
    pill_bg: str,
    pill_ink: str,
    visual_svg: str,
    title_size: int = 26,
) -> str:
    w, h = 560, 160
    badge_w = max(168, len(badge) * 7 + 26)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{aria}">
  <defs>
    {shared_font_css()}
    {shared_defs(p, uid, grid_step=24)}
    <clipPath id="{uid}_clip">
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="20" />
    </clipPath>
  </defs>
  <g clip-path="url(#{uid}_clip)">
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="20" fill="url(#{uid}_bg)" />
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="url(#{uid}_grid)" />
    <circle cx="470" cy="80" r="135" fill="{accent}" opacity="{"0.11" if p.mode == "light" else "0.18"}" />
{glass_card(6, 6, w - 12, h - 12, 18, uid, p, accent=accent, shadow=False)}

    <!-- Left Content -->
    <text x="24" y="36" class="monoB" font-size="10.5" fill="{accent}" letter-spacing="1.15">{eyebrow}</text>
    <text x="24" y="72" class="heroTitle" font-size="{title_size}" fill="{p.ink_primary}">{title}</text>
    <text x="24" y="98" class="mono" font-size="11.5" fill="{p.ink_secondary}">{sub}</text>
    <rect x="24" y="114" width="{badge_w}" height="24" rx="12" fill="{pill_bg}" stroke="{accent}" stroke-opacity="0.45" stroke-width="1" />
    <text x="{24 + badge_w / 2:.1f}" y="130" text-anchor="middle" class="monoB" font-size="10" fill="{pill_ink}">{badge}</text>

    <!-- Right Interactive Glass Visualizer -->
{visual_svg}
  </g>
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="20" fill="none" stroke="url(#{uid}_rim)" stroke-width="1.4" />
</svg>
'''


def _all_cards(p: ThemePalette) -> dict[str, str]:
    sub_box = "#ffffff" if p.mode == "light" else "#0c162d"
    sub_box_op = "0.86" if p.mode == "light" else "0.82"

    # 1. FxckStudio
    ac1 = "#ea580c" if p.mode == "light" else "#fb923c"
    pb1 = "#ffedd5" if p.mode == "light" else "#2a1205"
    pi1 = "#9a3412" if p.mode == "light" else "#fdba74"
    eq1 = []
    for i, (bh, bh2, dur) in enumerate([(14, 34, 0.9), (22, 44, 1.2), (10, 30, 0.8), (26, 48, 1.1), (18, 38, 1.25)]):
        bx = 344 + i * 11
        by = 122 - bh
        by2 = 122 - bh2
        eq1.append(
            f'<rect x="{bx}" y="{by}" width="6" height="{bh}" rx="3" fill="{ac1}" opacity="0.9">'
            f'<animate attributeName="height" values="{bh};{bh2};{bh}" dur="{dur}s" repeatCount="indefinite" />'
            f'<animate attributeName="y" values="{by};{by2};{by}" dur="{dur}s" repeatCount="indefinite" /></rect>'
        )
    vis1 = (
        f'    <text x="344" y="60" class="mono" font-size="9.5" fill="{p.ink_muted}">AUDIO SYNC</text>\n'
        + "\n".join(eq1)
        + f'\n    <g transform="translate(454, 20)">\n'
        f'      <rect x="0" y="0" width="72" height="120" rx="14" fill="{sub_box}" fill-opacity="{sub_box_op}" stroke="{ac1}" stroke-opacity="0.72" stroke-width="1.5" />\n'
        f'      <rect x="9" y="14" width="54" height="68" rx="7" fill="{p.track_bg}" stroke="{p.track_stroke}" />\n'
        f'      <rect x="11" y="18" width="50" height="3" rx="1.5" fill="{ac1}">\n'
        f'        <animate attributeName="y" values="18;75;18" dur="2.2s" repeatCount="indefinite" />\n'
        f'      </rect>\n'
        f'      <polygon points="31,40 31,58 47,49" fill="{ac1}" />\n'
        f'      <rect x="14" y="92" width="44" height="5" rx="2.5" fill="{ac1}" opacity="0.85" />\n'
        f'      <rect x="20" y="102" width="32" height="4" rx="2" fill="{p.ink_muted}" opacity="0.55" />\n'
        f'    </g>'
    )

    # 2. FxckFlow
    ac2 = p.emerald
    pb2 = "#d1fae5" if p.mode == "light" else "#052e23"
    pi2 = "#065f46" if p.mode == "light" else "#6ee7b7"
    wf2 = []
    for i, (bh, bh2, dur) in enumerate([(14, 40, 0.9), (24, 54, 1.15), (18, 46, 0.85), (30, 62, 1.05), (20, 50, 1.25), (26, 56, 0.95), (14, 38, 1.1)]):
        bx = 342 + i * 13
        by = 80 - bh / 2
        by2 = 80 - bh2 / 2
        wf2.append(
            f'<rect x="{bx}" y="{by:.1f}" width="6.5" height="{bh}" rx="3.25" fill="{ac2}" opacity="0.9">'
            f'<animate attributeName="height" values="{bh};{bh2};{bh}" dur="{dur}s" repeatCount="indefinite" />'
            f'<animate attributeName="y" values="{by:.1f};{by2:.1f};{by:.1f}" dur="{dur}s" repeatCount="indefinite" /></rect>'
        )
    vis2 = (
        "\n".join(wf2)
        + f'\n    <g transform="translate(496, 80)">\n'
        f'      <circle cx="0" cy="0" r="24" fill="none" stroke="{ac2}" stroke-width="1.5">\n'
        f'        <animate attributeName="r" values="20;34;20" dur="2.1s" repeatCount="indefinite" />\n'
        f'        <animate attributeName="opacity" values="0.72;0;0.72" dur="2.1s" repeatCount="indefinite" />\n'
        f'      </circle>\n'
        f'      <circle cx="0" cy="0" r="22" fill="{sub_box}" fill-opacity="{sub_box_op}" stroke="{ac2}" stroke-width="1.6" />\n'
        f'      <rect x="-5" y="-10" width="10" height="14" rx="5" fill="{ac2}" />\n'
        f'      <path d="M -9 1 A 9 9 0 0 0 9 1" fill="none" stroke="{ac2}" stroke-width="2" stroke-linecap="round" />\n'
        f'      <line x1="0" y1="10" x2="0" y2="14" stroke="{ac2}" stroke-width="2" stroke-linecap="round" />\n'
        f'    </g>'
    )

    # 3. FxckMcp
    ac3 = "#0284c7" if p.mode == "light" else "#38bdf8"
    pb3 = "#e0f2fe" if p.mode == "light" else "#082f49"
    pi3 = "#075985" if p.mode == "light" else "#7dd3fc"
    vis3 = f'''    <g transform="translate(324, 52)">
      <rect x="0" y="0" width="68" height="58" rx="12" fill="{sub_box}" fill-opacity="{sub_box_op}" stroke="{ac3}" stroke-width="1.4" />
      <text x="34" y="25" text-anchor="middle" class="monoB" font-size="10.5" fill="{ac3}">WEB AI</text>
      <text x="34" y="42" text-anchor="middle" class="mono" font-size="9" fill="{p.ink_muted}">Browser</text>
    </g>
    <line x1="394" y1="73" x2="466" y2="73" stroke="{ac3}" stroke-width="2" stroke-dasharray="4 4" opacity="0.6" />
    <line x1="394" y1="89" x2="466" y2="89" stroke="{p.teal}" stroke-width="2" stroke-dasharray="4 4" opacity="0.6" />
    <circle r="4" fill="{ac3}"><animateMotion dur="1.4s" repeatCount="indefinite" path="M 394 73 L 466 73" /></circle>
    <circle r="4" fill="{p.teal}"><animateMotion dur="1.4s" begin="0.7s" repeatCount="indefinite" path="M 466 89 L 394 89" /></circle>
    <g transform="translate(468, 52)">
      <rect x="0" y="0" width="68" height="58" rx="12" fill="{sub_box}" fill-opacity="{sub_box_op}" stroke="{p.teal}" stroke-width="1.4" />
      <text x="34" y="25" text-anchor="middle" class="monoB" font-size="10.5" fill="{p.teal}">LOCAL</text>
      <text x="34" y="42" text-anchor="middle" class="mono" font-size="9" fill="{p.ink_muted}">PC Jailed</text>
    </g>'''

    # 4. Erza's Heart
    ac4 = "#7c3aed" if p.mode == "light" else "#c084fc"
    pb4 = "#f3e8ff" if p.mode == "light" else "#2e1065"
    pi4 = "#5b21b6" if p.mode == "light" else "#e9d5ff"
    vis4 = f'''    <path d="M 326 84 L 356 84 L 368 64 L 380 104 L 394 44 L 408 98 L 420 84 L 456 84" fill="none" stroke="{p.rose}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="220" stroke-dashoffset="220">
      <animate attributeName="stroke-dashoffset" values="220;0;0;-220" dur="2.6s" repeatCount="indefinite" />
    </path>
    <g transform="translate(500, 80)">
      <circle cx="0" cy="0" r="32" fill="none" stroke="{ac4}" stroke-width="1.4" stroke-dasharray="5 5">
        <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="9s" repeatCount="indefinite" />
      </circle>
      <circle cx="0" cy="0" r="19" fill="{sub_box}" fill-opacity="{sub_box_op}" stroke="{p.rose}" stroke-width="1.8">
        <animate attributeName="r" values="17;21;17" dur="1.3s" repeatCount="indefinite" />
      </circle>
      <circle cx="32" cy="0" r="4" fill="{ac4}">
        <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="4.5s" repeatCount="indefinite" />
      </circle>
      <text x="0" y="4" text-anchor="middle" class="monoB" font-size="10" fill="{p.ink_primary}">BPM</text>
    </g>'''

    # 5. Antigravity Token Guard
    ac5 = p.cobalt
    pb5 = "#dbeafe" if p.mode == "light" else "#172554"
    pi5 = "#1e40af" if p.mode == "light" else "#93c5fd"
    dots5 = "".join(
        f'<circle cx="{18 + i * 40}" cy="98" r="4" fill="{c}">'
        f'<animate attributeName="opacity" values="0.3;1;0.3" dur="1.5s" begin="{i * 0.3:.1f}s" repeatCount="indefinite" /></circle>'
        for i, c in enumerate([p.cobalt, p.ice, p.indigo, ac4, p.emerald])
    )
    vis5 = f'''    <g transform="translate(340, 34)">
      <text x="0" y="12" class="mono" font-size="9.5" fill="{p.ink_muted}">BEFORE: 886M TOKENS</text>
      <rect x="0" y="18" width="194" height="12" rx="6" fill="{p.track_bg}" />
      <rect x="0" y="18" width="194" height="12" rx="6" fill="{p.rose}" opacity="0.72" />
      <text x="0" y="56" class="monoB" font-size="9.5" fill="{ac5}">AFTER: 213M (4.15x SAVED)</text>
      <rect x="0" y="62" width="194" height="12" rx="6" fill="{p.track_bg}" />
      <rect x="0" y="62" width="47" height="12" rx="6" fill="{ac5}">
        <animate attributeName="width" values="194;47;47;194" dur="4.2s" repeatCount="indefinite" />
      </rect>
      {dots5}
    </g>'''

    # 6. FxckPrivicy Guard
    ac6 = p.teal
    pb6 = "#ccfbf1" if p.mode == "light" else "#042f2e"
    pi6 = "#115e59" if p.mode == "light" else "#5eead4"
    vis6 = f'''    <g transform="translate(336, 26)">
      <rect x="0" y="0" width="202" height="108" rx="14" fill="{sub_box}" fill-opacity="{sub_box_op}" stroke="{p.track_stroke}" />
      <g transform="translate(46, 54)">
        <circle cx="0" cy="0" r="24" fill="none" stroke="{ac6}" stroke-width="1.3" opacity="0.45">
          <animate attributeName="r" values="18;30;18" dur="2.6s" repeatCount="indefinite" />
          <animate attributeName="opacity" values="0.7;0.1;0.7" dur="2.6s" repeatCount="indefinite" />
        </circle>
        <circle cx="0" cy="0" r="22" fill="{pb6}" fill-opacity="0.7" stroke="{ac6}" stroke-width="1.5" />
        <path d="M 0 -13 L 11 -8 V 2 C 11 9 6 14 0 16 C -6 14 -11 9 -11 2 V -8 Z" fill="none" stroke="{ac6}" stroke-width="2" stroke-linejoin="round" />
        <path d="M -4 2 L -1 5 L 5 -2" fill="none" stroke="{p.emerald}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
      </g>
      <text x="86" y="26" class="monoB" font-size="9.5" fill="{ac6}">LOCAL VAULT</text>
      <text x="86" y="45" class="mono" font-size="9" fill="{p.ink_secondary}">27,577 SITES</text>
      <rect x="86" y="51" width="100" height="5" rx="2.5" fill="{p.track_bg}" />
      <rect x="86" y="51" width="88" height="5" rx="2.5" fill="{ac6}">
        <animate attributeName="width" values="36;88;88" dur="3.0s" repeatCount="indefinite" />
      </rect>
      <text x="86" y="72" class="mono" font-size="9" fill="{p.ink_secondary}">1,346 BROKERS</text>
      <rect x="86" y="78" width="100" height="5" rx="2.5" fill="{p.track_bg}" />
      <rect x="86" y="78" width="74" height="5" rx="2.5" fill="{p.emerald}">
        <animate attributeName="width" values="28;74;74" dur="3.4s" repeatCount="indefinite" />
      </rect>
      <text x="86" y="98" class="monoB" font-size="8.5" fill="{p.emerald}">0 TELEMETRY · LOCAL</text>
    </g>'''

    specs = [
        ("card-fxckstudio", "FxckStudio animated card", "RUST VIDEO ENGINE · v2.2.0", "FxckStudio", "~3.9 MB binary · 32 MCP tools", "9:16 SHORTS · 48 PACKS", ac1, pb1, pi1, vis1, 26),
        ("card-fxckflow", "FxckFlow animated card", "ANDROID VOICE AI · v1.1.0", "FxckFlow", "Rust JNI · Compose · whisper.cpp", "$0/MO · NO SUBSCRIPTION", ac2, pb2, pi2, vis2, 26),
        ("card-fxckmcp", "FxckMcp animated card", "RUST + NODE MCP BRIDGE · v2.0.4", "FxckMcp", "Claude · ChatGPT · Gemini -> PC", "36 TOOLS · 0 NPM DEPS", ac3, pb3, pi3, vis3, 26),
        ("card-erza-heart", "Erza's Heart animated card", "AFFECTIVE RUST ENGINE · v2.1.0", "Erza's Heart", "erza-heart + erza-ears · Rust 2024", "~663 KiB VM · LIVING STATE", ac4, pb4, pi4, vis4, 26),
        ("card-atg", "Antigravity Token Guard animated card", "5-LAYER CACHE PIPELINE · v1.3.4", "Antigravity Token Guard", "Python stdlib · 100% Full-Res Vision", "4.15x LESS INPUT TOKENS", ac5, pb5, pi5, vis5, 22),
        ("card-fxckprivicy-guard", "FxckPrivicy Guard animated card", "LOCAL PRIVACY SUITE · v0.2.0", "FxckPrivicy Guard", "Rust eframe · --json CLI · GDPR/CCPA", "27.5K SITES · 1,346 BROKERS", ac6, pb6, pi6, vis6, 24),
    ]
    return {
        stem: _card_shell(p, f"{stem}_{p.mode}", aria, eye, ttl, sub, bdg, ac, pb, pi, vis, tsz)
        for stem, aria, eye, ttl, sub, bdg, ac, pb, pi, vis, tsz in specs
    }


def _ecosystem_svg(p: ThemePalette) -> str:
    uid = f"eco_{p.mode}"
    w, h = 1200, 372
    ac1 = "#ea580c" if p.mode == "light" else "#fb923c"
    ac4 = "#7c3aed" if p.mode == "light" else "#c084fc"

    conduits = [
        ("M 334 78 C 436 78, 454 190, 505 190", ac1, "2.6s", "1.1s"),
        ("M 334 190 L 505 190", p.emerald, "2.1s", "1.1s"),
        ("M 334 302 C 436 302, 454 190, 505 190", p.ice, "2.9s", "1.1s"),
        ("M 695 190 C 746 190, 764 78, 866 78", ac4, "2.7s", "1.2s"),
        ("M 695 190 L 866 190", p.cobalt, "2.2s", "1.2s"),
        ("M 695 190 C 746 190, 764 302, 866 302", p.teal, "3.0s", "1.2s"),
    ]
    conduit_xml = []
    for path_d, col, dur, beg in conduits:
        conduit_xml.append(
            f'    <path d="{path_d}" fill="none" stroke="{col}" stroke-width="2" stroke-opacity="0.38" stroke-dasharray="5 5" />\n'
            f'    <circle r="4.5" fill="{col}"><animateMotion dur="{dur}" repeatCount="indefinite" path="{path_d}" /></circle>\n'
            f'    <circle r="3" fill="{p.cobalt}" opacity="0.8"><animateMotion dur="{dur}" begin="{beg}" repeatCount="indefinite" keyPoints="1;0" keyTimes="0;1" calcMode="linear" path="{path_d}" /></circle>'
        )

    left_nodes = [
        (44, "FxckStudio", "9:16 Shorts · 32 MCP Tools", ac1),
        (156, "FxckFlow", "Android Voice · Rust JNI · $0/mo", p.emerald),
        (268, "FxckMcp", "Web AI -&gt; PC Bridge · 1,791 req/s", p.ice),
    ]
    right_nodes = [
        (44, "Erza's Heart", "Affective Rust Core + Music DSP", ac4),
        (156, "Token Guard", "5-Layer Pipeline · 4.15x Savings", p.cobalt),
        (268, "FxckPrivicy Guard", "27.5K Sites · 1,346 Brokers · Local", p.teal),
    ]

    nodes_xml = []
    for ny, ttl, sub, col in left_nodes:
        nodes_xml.append(
            glass_card(34, ny, 300, 70, 16, uid, p, accent=col)
            + f'\n    <rect x="44" y="{ny + 16}" width="4" height="38" rx="2" fill="{col}" />\n'
            f'    <text x="60" y="{ny + 31}" class="disp" font-size="16" fill="{p.ink_primary}">{ttl}</text>\n'
            f'    <text x="60" y="{ny + 52}" class="sub" font-size="12" fill="{p.ink_secondary}">{sub}</text>\n'
            f'    <circle cx="316" cy="{ny + 35}" r="4" fill="{col}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite" /></circle>'
        )
    for ny, ttl, sub, col in right_nodes:
        nodes_xml.append(
            glass_card(866, ny, 300, 70, 16, uid, p, accent=col)
            + f'\n    <rect x="1152" y="{ny + 16}" width="4" height="38" rx="2" fill="{col}" />\n'
            f'    <text x="892" y="{ny + 31}" class="disp" font-size="16" fill="{p.ink_primary}">{ttl}</text>\n'
            f'    <text x="892" y="{ny + 52}" class="sub" font-size="12" fill="{p.ink_secondary}">{sub}</text>\n'
            f'    <circle cx="880" cy="{ny + 35}" r="4" fill="{col}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite" /></circle>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Local-First Ecosystem Architecture Map">
  <defs>
    {shared_font_css()}
    {shared_defs(p, uid, grid_step=30)}
    <clipPath id="{uid}_clip">
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="22" />
    </clipPath>
  </defs>
  <g clip-path="url(#{uid}_clip)">
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="22" fill="url(#{uid}_bg)" />
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="url(#{uid}_grid)" />
    <circle cx="600" cy="190" r="200" fill="url(#{uid}_orbA)" />
    <circle cx="240" cy="190" r="170" fill="url(#{uid}_orbB)" />
    <circle cx="960" cy="190" r="170" fill="url(#{uid}_orbC)" />

    <text x="184" y="27" text-anchor="middle" class="monoB" font-size="10.5" fill="{p.ink_muted}" letter-spacing="1.2">CREATE · VOICE · BRIDGE</text>
    <text x="600" y="27" text-anchor="middle" class="monoB" font-size="10.5" fill="{p.cobalt}" letter-spacing="1.4">04 // ECOSYSTEM ARCHITECTURE</text>
    <text x="1016" y="27" text-anchor="middle" class="monoB" font-size="10.5" fill="{p.ink_muted}" letter-spacing="1.2">AFFECT · EFFICIENCY · PRIVACY</text>

    <circle cx="600" cy="190" r="82" fill="none" stroke="{p.cobalt}" stroke-width="1.3" opacity="0.42">
      <animate attributeName="r" values="80;122;80" dur="4s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.5;0;0.5" dur="4s" repeatCount="indefinite" />
    </circle>
    <circle cx="600" cy="190" r="98" fill="none" stroke="{p.ice}" stroke-width="1" stroke-dasharray="4 6" opacity="0.45">
      <animateTransform attributeName="transform" type="rotate" from="0 600 190" to="360 600 190" dur="26s" repeatCount="indefinite" />
    </circle>

{chr(10).join(conduit_xml)}

    <!-- Center Liquid Glass Core -->
{glass_card(505, 124, 190, 132, 22, uid, p)}
{crystal_emblem(600, 146, 15, uid, p)}
    <text x="600" y="172" text-anchor="middle" class="monoB" font-size="10.5" fill="{p.cobalt}" letter-spacing="1.1">YOUR HARDWARE</text>
    <text x="600" y="198" text-anchor="middle" class="heroTitle" font-size="20" fill="{p.ink_primary}">Local-First</text>
    <text x="600" y="220" text-anchor="middle" class="heroTitle" font-size="19" fill="{p.ice}">AI Core</text>
    <text x="600" y="241" text-anchor="middle" class="mono" font-size="10.5" fill="{p.ink_muted}">PC · Android · VM</text>

{chr(10).join(nodes_xml)}
  </g>
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="22" fill="none" stroke="url(#{uid}_rim)" stroke-width="1.5" />
</svg>
'''


def _terminal_svg(p: ThemePalette) -> str:
    uid = f"trm_{p.mode}"
    w, h = 1200, 298
    hdr_fill = "#e8f0fc" if p.mode == "light" else "#0f1932"
    rows = [
        ("node fxckmcp.js --headless", "&#10003; MCP bridge online · 1,791 req/s · 0 npm dependencies", p.ice, 0),
        ("python bin/atg.py doctor", "&#10003; 5-layer cache active · 886M -&gt; 213M tokens (4.15x savings)", p.cobalt, 1),
        ("fxckstudio serve --mcp", "&#10003; ~3.9 MB Rust binary · 32 MCP tools · 48 9:16 style packs", "#ea580c" if p.mode == "light" else "#fb923c", 2),
        ("cargo run --profile vm -p erza-heart", "&#10003; ~663 KiB affective core · 55/55 tests · music DSP", "#7c3aed" if p.mode == "light" else "#c084fc", 3),
        ("fxckprivicy-guard --json summary", "&#10003; 27,577 sites · 1,346 data brokers · 4,017 guides · 0 telemetry", p.teal, 4),
    ]
    lines = []
    for idx, (cmd, out, col, beg) in enumerate(rows):
        y = 84 + idx * 38
        lines.append(
            f'  <g transform="translate(32, {y})">\n'
            f'    <text x="0" y="0" class="monoB" font-size="13.5" fill="{p.emerald}">$</text>\n'
            f'    <text x="20" y="0" class="mono" font-size="13.5" fill="{p.ink_primary}">{cmd}</text>\n'
            f'    <text x="390" y="0" class="monoB" font-size="13" fill="{col}">{out}\n'
            f'      <animate attributeName="opacity" values="0.52;1;0.52" dur="4s" begin="{beg}s" repeatCount="indefinite" />\n'
            f'    </text>\n'
            f'  </g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Animated CLI Quick-Start Showcase">
  <defs>
    {shared_font_css()}
    {shared_defs(p, uid, grid_step=28)}
    <clipPath id="{uid}_clip">
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="20" />
    </clipPath>
  </defs>
  <g clip-path="url(#{uid}_clip)">
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="20" fill="url(#{uid}_bg)" />
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="url(#{uid}_grid)" />
{glass_card(8, 8, w - 16, h - 16, 18, uid, p, accent=p.cobalt)}

    <rect x="9" y="9" width="{w - 18}" height="38" rx="12" fill="{hdr_fill}" fill-opacity="0.75" />
    <circle cx="30" cy="28" r="5.5" fill="#ef4444" opacity="0.85" />
    <circle cx="50" cy="28" r="5.5" fill="#f59e0b" opacity="0.85" />
    <circle cx="70" cy="28" r="5.5" fill="#10b981" opacity="0.85" />
    <text x="600" y="32" text-anchor="middle" class="mono" font-size="12" fill="{p.ink_secondary}">akshat@local-first:~/zackruce — zsh</text>
    <rect x="1032" y="17" width="144" height="22" rx="11" fill="{p.pill_fill}" fill-opacity="{p.pill_op}" stroke="{p.pill_stroke}" stroke-opacity="{p.pill_stroke_op}" />
    <text x="1104" y="32" text-anchor="middle" class="monoB" font-size="9.5" fill="{p.cobalt}">CLI · AGENTS.md</text>

{chr(10).join(lines)}

    <g transform="translate(32, 272)">
      <text x="0" y="0" class="monoB" font-size="13.5" fill="{p.emerald}">$</text>
      <text x="20" y="0" class="mono" font-size="13.5" fill="{p.ink_muted}">ready for your next local-first build...</text>
      <rect x="358" y="-12" width="9" height="16" rx="1.5" fill="{p.cobalt}" class="cur" />
    </g>
  </g>
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="20" fill="none" stroke="url(#{uid}_rim)" stroke-width="1.4" />
</svg>
'''


def _footer_svg(p: ThemePalette) -> str:
    uid = f"fw_{p.mode}"
    w, h = 1200, 118
    # Atmospheric Space Orbit horizon arc matching 06 // SPACE FINALE
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Akshat Kumar Singh footer wave">
  <defs>
    {shared_font_css()}
    {shared_defs(p, uid, grid_step=30)}
    <radialGradient id="{uid}_planet" cx="50%" cy="135%" r="85%">
      <stop offset="0%" stop-color="{p.cobalt}" stop-opacity="{"0.28" if p.mode == "light" else "0.55"}" />
      <stop offset="48%" stop-color="{p.ice}" stop-opacity="{"0.16" if p.mode == "light" else "0.26"}" />
      <stop offset="100%" stop-color="{p.cobalt}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="{uid}_clip">
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="20" />
    </clipPath>
  </defs>
  <g clip-path="url(#{uid}_clip)">
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="20" fill="url(#{uid}_bg)" />
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="url(#{uid}_grid)" />
    <rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="url(#{uid}_planet)" />

    <!-- Earth Horizon Arcs (06 // SPACE FINALE) -->
    <path d="M -80 116 Q 600 44 1280 116" fill="none" stroke="{p.cobalt}" stroke-width="3" stroke-opacity="{"0.45" if p.mode == "light" else "0.78"}" />
    <path d="M -80 124 Q 600 58 1280 124" fill="none" stroke="{p.ice}" stroke-width="1.4" stroke-opacity="0.45" />

{render_3d_cross_pipe(108, 56, 20, (24, -30, 18), "cobalt", alpha=0.88)}
{render_3d_cross_pipe(1092, 56, 20, (-22, 34, -14), "porcelain" if p.mode == "light" else "iceglass", alpha=0.88)}

{glass_card(240, 24, 720, 48, 24, uid, p, accent=p.cobalt)}
{crystal_emblem(266, 48, 15, uid, p)}
    <text x="610" y="53" text-anchor="middle" class="monoB" font-size="12.5" fill="{p.ink_primary}">
      Built local-first by Akshat Kumar Singh (@zackruce) · Zero bloat · MIT Open Source
    </text>
  </g>
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="20" fill="none" stroke="url(#{uid}_rim)" stroke-width="1.4" />
</svg>
'''


def _write_validated(path: Path, svg: str) -> None:
    validate_svg_xml(svg)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8", newline="\n")


def main() -> int:
    variants = [(LIGHT, ""), (DARK, "-dark")]
    count = 0
    for pal, suffix in variants:
        _write_validated(ASSETS_DIR / f"banner{suffix}.svg", _banner_svg(pal))
        _write_validated(ASSETS_DIR / f"highlights{suffix}.svg", _highlights_svg(pal))
        _write_validated(ASSETS_DIR / f"ecosystem{suffix}.svg", _ecosystem_svg(pal))
        _write_validated(ASSETS_DIR / f"terminal{suffix}.svg", _terminal_svg(pal))
        _write_validated(ASSETS_DIR / f"footer-wave{suffix}.svg", _footer_svg(pal))
        count += 5
        for stem, svg in _all_cards(pal).items():
            _write_validated(ASSETS_DIR / f"{stem}{suffix}.svg", svg)
            count += 1
    print(f"Generated and XML-validated {count} Light + Dark Liquid Glass profile SVGs in {ASSETS_DIR}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
