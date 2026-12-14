#!/usr/bin/env python3
"""Shared Liquid Glass, Glacial Pearl, and Isometric 3D Pipe primitives.

Provides dual-theme palettes (Glacial Pearl Light & Obsidian Void Dark) matching
the unified-looped-v2 portfolio aesthetic along with reusable SVG defs, glass
card frames, crystal shards, horizon arcs, and isometric 3D cross-pipe clusters.
"""

from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from dataclasses import dataclass


@dataclass(frozen=True)
class ThemePalette:
    mode: str
    bg_start: str
    bg_mid: str
    bg_end: str
    grid_stroke: str
    grid_opacity: str
    orb_a: str
    orb_a_op: str
    orb_b: str
    orb_b_op: str
    orb_c: str
    orb_c_op: str
    glass_top: str
    glass_top_op: str
    glass_mid: str
    glass_mid_op: str
    glass_bot: str
    glass_bot_op: str
    glass_sub_fill: str
    glass_sub_op: str
    rim_top: str
    rim_top_op: str
    rim_bot: str
    rim_bot_op: str
    frame_outer: str
    frame_outer_op: str
    pill_fill: str
    pill_op: str
    pill_stroke: str
    pill_stroke_op: str
    ink_primary: str
    ink_secondary: str
    ink_muted: str
    cobalt: str
    ice: str
    teal: str
    emerald: str
    amber: str
    rose: str
    indigo: str
    track_bg: str
    track_stroke: str
    facet_light: str
    facet_mid: str
    facet_dark: str
    title_grad_0: str
    title_grad_1: str
    title_grad_2: str
    shadow_color: str
    shadow_opacity: str


LIGHT = ThemePalette(
    mode="light",
    bg_start="#f5f9ff",
    bg_mid="#ebf3fe",
    bg_end="#e0ecfc",
    grid_stroke="#1d57d6",
    grid_opacity="0.06",
    orb_a="#93c5fd",
    orb_a_op="0.34",
    orb_b="#bfdbfe",
    orb_b_op="0.42",
    orb_c="#ffffff",
    orb_c_op="0.72",
    glass_top="#ffffff",
    glass_top_op="0.86",
    glass_mid="#eff6ff",
    glass_mid_op="0.72",
    glass_bot="#ffffff",
    glass_bot_op="0.82",
    glass_sub_fill="#ffffff",
    glass_sub_op="0.68",
    rim_top="#ffffff",
    rim_top_op="0.98",
    rim_bot="#93c5fd",
    rim_bot_op="0.42",
    frame_outer="#1e3a8a",
    frame_outer_op="0.11",
    pill_fill="#ffffff",
    pill_op="0.80",
    pill_stroke="#1d4ed8",
    pill_stroke_op="0.16",
    ink_primary="#0b1526",
    ink_secondary="#2d4263",
    ink_muted="#52688a",
    cobalt="#2563eb",
    ice="#1d57d6",
    teal="#0d9488",
    emerald="#059669",
    amber="#d97706",
    rose="#e11d48",
    indigo="#4f46e5",
    track_bg="#dbeafe",
    track_stroke="#bfdbfe",
    facet_light="#ffffff",
    facet_mid="#dbeafe",
    facet_dark="#bfdbfe",
    title_grad_0="#0b1526",
    title_grad_1="#1d4ed8",
    title_grad_2="#3b82f6",
    shadow_color="#0f244c",
    shadow_opacity="0.10",
)

DARK = ThemePalette(
    mode="dark",
    bg_start="#040711",
    bg_mid="#081022",
    bg_end="#050a18",
    grid_stroke="#8ec5ff",
    grid_opacity="0.06",
    orb_a="#2563eb",
    orb_a_op="0.26",
    orb_b="#38bdf8",
    orb_b_op="0.16",
    orb_c="#4f46e5",
    orb_c_op="0.20",
    glass_top="#162447",
    glass_top_op="0.68",
    glass_mid="#0b1329",
    glass_mid_op="0.54",
    glass_bot="#111d3a",
    glass_bot_op="0.64",
    glass_sub_fill="#0d1730",
    glass_sub_op="0.72",
    rim_top="#ffffff",
    rim_top_op="0.26",
    rim_bot="#7dd3fc",
    rim_bot_op="0.14",
    frame_outer="#8ec5ff",
    frame_outer_op="0.20",
    pill_fill="#0f1c38",
    pill_op="0.78",
    pill_stroke="#8ec5ff",
    pill_stroke_op="0.24",
    ink_primary="#f2f7ff",
    ink_secondary="#b4c5de",
    ink_muted="#7c92b4",
    cobalt="#4c86ff",
    ice="#8ec5ff",
    teal="#2dd4bf",
    emerald="#34d399",
    amber="#fbbf24",
    rose="#fb7185",
    indigo="#818cf8",
    track_bg="#0c162d",
    track_stroke="#1e3156",
    facet_light="#1d3566",
    facet_mid="#102042",
    facet_dark="#09132a",
    title_grad_0="#ffffff",
    title_grad_1="#a8d5ff",
    title_grad_2="#4c86ff",
    shadow_color="#000000",
    shadow_opacity="0.45",
)


def validate_svg_xml(svg_text: str) -> None:
    """Strictly validate SVG XML structure so GitHub and Camo render it cleanly."""
    try:
        ET.fromstring(svg_text.encode("utf-8"))
    except ET.ParseError as exc:
        raise RuntimeError(f"Generated SVG failed XML validation: {exc}") from exc


def shared_font_css(extra_css: str = "") -> str:
    """Return consistent typography and micro-animation CSS for SVG artwork."""
    return (
        "<style><![CDATA[\n"
        "  .disp { font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; font-weight: 700; letter-spacing: -0.02em; }\n"
        "  .heroTitle { font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; font-weight: 800; letter-spacing: -0.03em; }\n"
        "  .sub { font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; font-weight: 500; }\n"
        "  .mono { font-family: 'IBM Plex Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Consolas, monospace; font-weight: 500; }\n"
        "  .monoB { font-family: 'IBM Plex Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Consolas, monospace; font-weight: 700; }\n"
        "  @keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }\n"
        "  .cur { animation: blink 1.05s infinite; }\n"
        f"{extra_css}\n"
        "]]></style>"
    )


def shared_defs(p: ThemePalette, uid: str, grid_step: int = 36) -> str:
    """Generate core Liquid Glass gradients, specular rims, caustics, and shadows."""
    return f"""
    <linearGradient id="{uid}_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{p.bg_start}" />
      <stop offset="52%" stop-color="{p.bg_mid}" />
      <stop offset="100%" stop-color="{p.bg_end}" />
    </linearGradient>

    <linearGradient id="{uid}_glass" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{p.glass_top}" stop-opacity="{p.glass_top_op}" />
      <stop offset="55%" stop-color="{p.glass_mid}" stop-opacity="{p.glass_mid_op}" />
      <stop offset="100%" stop-color="{p.glass_bot}" stop-opacity="{p.glass_bot_op}" />
    </linearGradient>

    <linearGradient id="{uid}_rim" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{p.rim_top}" stop-opacity="{p.rim_top_op}" />
      <stop offset="38%" stop-color="{p.frame_outer}" stop-opacity="{p.frame_outer_op}" />
      <stop offset="100%" stop-color="{p.rim_bot}" stop-opacity="{p.rim_bot_op}" />
    </linearGradient>

    <linearGradient id="{uid}_sheen" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0" />
      <stop offset="30%" stop-color="#ffffff" stop-opacity="{"0.85" if p.mode == "light" else "0.32"}" />
      <stop offset="70%" stop-color="{p.ice}" stop-opacity="{"0.28" if p.mode == "light" else "0.24"}" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </linearGradient>

    <linearGradient id="{uid}_titleGrad" x1="0%" y1="0%" x2="100%" y2="20%">
      <stop offset="0%" stop-color="{p.title_grad_0}" />
      <stop offset="58%" stop-color="{p.title_grad_1}" />
      <stop offset="100%" stop-color="{p.title_grad_2}" />
    </linearGradient>

    <radialGradient id="{uid}_orbA" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p.orb_a}" stop-opacity="{p.orb_a_op}" />
      <stop offset="100%" stop-color="{p.orb_a}" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="{uid}_orbB" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p.orb_b}" stop-opacity="{p.orb_b_op}" />
      <stop offset="100%" stop-color="{p.orb_b}" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="{uid}_orbC" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p.orb_c}" stop-opacity="{p.orb_c_op}" />
      <stop offset="100%" stop-color="{p.orb_c}" stop-opacity="0" />
    </radialGradient>

    <pattern id="{uid}_grid" width="{grid_step}" height="{grid_step}" patternUnits="userSpaceOnUse">
      <path d="M {grid_step} 0 L 0 0 0 {grid_step}" fill="none" stroke="{p.grid_stroke}" stroke-width="0.8" opacity="{p.grid_opacity}" />
    </pattern>

    <filter id="{uid}_glow" x="-35%" y="-35%" width="170%" height="170%">
      <feGaussianBlur stdDeviation="3.2" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <filter id="{uid}_shadow" x="-12%" y="-18%" width="124%" height="145%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="6" result="b" />
      <feOffset dx="0" dy="6" result="o" />
      <feFlood flood-color="{p.shadow_color}" flood-opacity="{p.shadow_opacity}" result="c" />
      <feComposite in="c" in2="o" operator="in" result="s" />
      <feMerge>
        <feMergeNode in="s" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>"""


def glass_card(
    x: float,
    y: float,
    w: float,
    h: float,
    rx: float,
    uid: str,
    p: ThemePalette,
    accent: str | None = None,
    shadow: bool = True,
) -> str:
    """Render an iOS 27 optical Liquid Glass panel with specular top bevel."""
    filt = f' filter="url(#{uid}_shadow)"' if shadow else ""
    accent_bar = ""
    if accent:
        accent_bar = (
            f'\n    <rect x="{x + 18:.1f}" y="{y + 0.8:.1f}" width="{min(88.0, w * 0.28):.1f}" '
            f'height="2.5" rx="1.25" fill="{accent}" opacity="0.92" />'
        )
    return (
        f'  <g{filt}>\n'
        f'    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" '
        f'fill="url(#{uid}_glass)" stroke="url(#{uid}_rim)" stroke-width="1.35" />\n'
        f'    <rect x="{x + 1:.1f}" y="{y + 1:.1f}" width="{w - 2:.1f}" height="{h - 2:.1f}" rx="{max(4.0, rx - 1):.1f}" '
        f'fill="none" stroke="{p.rim_top}" stroke-opacity="{"0.65" if p.mode == "light" else "0.14"}" stroke-width="0.8" />\n'
        f'    <line x1="{x + rx:.1f}" y1="{y + 1.2:.1f}" x2="{x + w - rx:.1f}" y2="{y + 1.2:.1f}" '
        f'stroke="url(#{uid}_sheen)" stroke-width="1.6" stroke-linecap="round" />'
        f'{accent_bar}\n'
        f'  </g>'
    )


def crystal_emblem(cx: float, cy: float, size: float, uid: str, p: ThemePalette) -> str:
    """Render the diamond Liquid Glass brand crystal emblem matching favicon & navbar."""
    r = size / 2.0
    ir = r * 0.56
    return (
        f'  <g transform="translate({cx:.1f}, {cy:.1f})">\n'
        f'    <polygon points="0,{-r:.1f} {r:.1f},0 0,{r:.1f} {-r:.1f},0" '
        f'fill="{p.cobalt}" fill-opacity="0.16" stroke="{p.cobalt}" stroke-width="1.6" />\n'
        f'    <polygon points="0,{-ir:.1f} {ir:.1f},0 0,{ir:.1f} {-ir:.1f},0" '
        f'fill="{p.cobalt}" fill-opacity="0.45" />\n'
        f'    <circle cx="0" cy="0" r="{max(1.8, r * 0.18):.1f}" fill="{p.rim_top}" />\n'
        f'  </g>'
    )


def _rot_vec(v: tuple[float, float, float], rx: float, ry: float, rz: float) -> tuple[float, float, float]:
    x, y, z = v
    cx, sx = math.cos(rx), math.sin(rx)
    y, z = y * cx - z * sx, y * sx + z * cx
    cy, sy = math.cos(ry), math.sin(ry)
    x, z = x * cy + z * sy, -x * sy + z * cy
    cz, sz = math.cos(rz), math.sin(rz)
    x, y = x * cz - y * sz, x * sz + y * cz
    return x, y, z


PIPE_MATERIALS: dict[str, dict[str, str]] = {
    "cobalt": {
        "body_hi": "#60a5fa",
        "body_mid": "#2563eb",
        "body_lo": "#173ca6",
        "cap": "#3b82f6",
        "cap_stroke": "#93c5fd",
        "bore": "#0b1e54",
    },
    "porcelain": {
        "body_hi": "#ffffff",
        "body_mid": "#e5eef9",
        "body_lo": "#b3c5df",
        "cap": "#f4f8ff",
        "cap_stroke": "#ffffff",
        "bore": "#6d83a3",
    },
    "obsidian": {
        "body_hi": "#475569",
        "body_mid": "#1e293b",
        "body_lo": "#0b1220",
        "cap": "#334155",
        "cap_stroke": "#64748b",
        "bore": "#040812",
    },
    "iceglass": {
        "body_hi": "#dbeafe",
        "body_mid": "#93c5fd",
        "body_lo": "#4f86eb",
        "cap": "#bfdbfe",
        "cap_stroke": "#ffffff",
        "bore": "#2c54a8",
    },
}


def render_3d_cross_pipe(
    cx: float,
    cy: float,
    scale: float,
    rot_deg: tuple[float, float, float],
    material_name: str,
    alpha: float = 1.0,
) -> str:
    """Render an orthographic-3D rotated 6-way cylindrical pipe jack sculpture."""
    mat = PIPE_MATERIALS[material_name]
    rx, ry, rz = (math.radians(a) for a in rot_deg)
    arms_3d = [
        (1.0, 0.0, 0.0),
        (-1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, -1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.0, 0.0, -1.0),
    ]
    arm_len = scale * 1.0
    tube_r = scale * 0.34
    bore_r = tube_r * 0.44

    items: list[tuple[float, str]] = []
    # Core junction sphere/hub at depth 0
    hub_svg = (
        f'<circle cx="0" cy="0" r="{tube_r * 1.16:.2f}" '
        f'fill="{mat["body_mid"]}" stroke="{mat["body_lo"]}" stroke-width="0.9" />'
    )
    items.append((0.0, hub_svg))

    for dir_v in arms_3d:
        vx, vy, vz = _rot_vec(dir_v, rx, ry, rz)
        # Screen Y is downward, SVG Z depth sorted from back (negative) to front (positive)
        ex, ey, ez = vx * arm_len, -vy * arm_len, vz * arm_len
        plen = math.hypot(ex, ey)

        # Orthogonal screen perpendicular for cylinder thickness
        if plen > 1e-3:
            px, py = -ey / plen, ex / plen
        else:
            px, py = 1.0, 0.0

        # Shade based on normal direction
        shade = mat["body_hi"] if ey < -0.15 * arm_len else (mat["body_mid"] if abs(ey) <= 0.42 * arm_len else mat["body_lo"])
        parts: list[str] = []
        if plen > 1.5:
            p1x, p1y = px * tube_r, py * tube_r
            p2x, p2y = ex + px * tube_r, ey + py * tube_r
            p3x, p3y = ex - px * tube_r, ey - py * tube_r
            p4x, p4y = -px * tube_r, -py * tube_r
            parts.append(
                f'<polygon points="{p1x:.2f},{p1y:.2f} {p2x:.2f},{p2y:.2f} {p3x:.2f},{p3y:.2f} {p4x:.2f},{p4y:.2f}" '
                f'fill="{shade}" />'
            )
            # Highlight strip along upper-left ridge of arm
            hx1, hy1 = px * (tube_r * 0.42), py * (tube_r * 0.42)
            hx2, hy2 = ex + hx1, ey + hy1
            parts.append(
                f'<line x1="{hx1:.2f}" y1="{hy1:.2f}" x2="{hx2:.2f}" y2="{hy2:.2f}" '
                f'stroke="{mat["body_hi"]}" stroke-opacity="0.62" stroke-width="{max(1.4, tube_r * 0.28):.2f}" stroke-linecap="round" />'
            )

        # End cap ellipse foreshortened by viewing angle
        foreshort = max(0.28, abs(vz))
        ang_deg = math.degrees(math.atan2(ey, ex)) if plen > 1e-3 else 0.0
        parts.append(
            f'<g transform="translate({ex:.2f}, {ey:.2f}) rotate({ang_deg:.2f})">'
            f'<ellipse cx="0" cy="0" rx="{tube_r * foreshort:.2f}" ry="{tube_r:.2f}" '
            f'fill="{mat["cap"]}" stroke="{mat["cap_stroke"]}" stroke-opacity="0.72" stroke-width="1.0" />'
            f'<ellipse cx="0" cy="0" rx="{bore_r * foreshort:.2f}" ry="{bore_r:.2f}" '
            f'fill="{mat["bore"]}" />'
            f'</g>'
        )
        items.append((ez * 0.5, "".join(parts)))

    items.sort(key=lambda t: t[0])
    op_attr = f' opacity="{alpha:.2f}"' if alpha < 0.99 else ""
    inner = "\n      ".join(svg for _, svg in items)
    return (
        f'    <g transform="translate({cx:.1f}, {cy:.1f})"{op_attr}>\n'
        f'      {inner}\n'
        f'    </g>'
    )


def render_pipe_cluster(
    cx: float,
    cy: float,
    scale: float,
    p: ThemePalette,
    uid: str,
) -> str:
    """Render the signature 00 // PIPE STAGE multi-connector isometric sculpture cluster."""
    # Back-to-front cluster of interconnected 6-way jacks matching unified-looped-v2 stage
    jacks = [
        # (dx, dy, s_mult, (rx, ry, rz), material, float_dur, float_dy)
        (-0.82, -0.58, 0.72, (24, -36, 18), "obsidian", "6.2s", -4),
        (0.76, -0.64, 0.76, (-18, 42, -24), "porcelain", "5.8s", 4),
        (-0.92, 0.48, 0.78, (35, 22, -16), "porcelain", "6.6s", -3),
        (0.84, 0.50, 0.74, (-32, -28, 22), "cobalt", "5.4s", 5),
        (-0.22, -0.18, 0.92, (26, -24, 34), "cobalt", "5.0s", -5),
        (0.28, 0.24, 0.88, (-28, 30, -18), "porcelain", "5.6s", 4),
        (0.36, -0.24, 0.70, (18, 52, 26), "iceglass", "6.0s", -4),
        (-0.26, 0.36, 0.78, (42, -16, -28), "obsidian", "6.4s", 3),
    ]
    out: list[str] = [f'  <g filter="url(#{uid}_shadow)">']
    for idx, (dx, dy, sm, rot, mat, dur, fdy) in enumerate(jacks):
        jx = cx + dx * scale
        jy = cy + dy * scale
        pipe_xml = render_3d_cross_pipe(0.0, 0.0, scale * 0.44 * sm, rot, mat)
        out.append(
            f'    <g transform="translate({jx:.1f}, {jy:.1f})">\n'
            f'      <g>\n'
            f'        <animateTransform attributeName="transform" type="translate" '
            f'values="0,0;0,{fdy};0,0" dur="{dur}" begin="{idx * 0.35:.2f}s" repeatCount="indefinite" />\n'
            f'        {pipe_xml}\n'
            f'      </g>\n'
            f'    </g>'
        )
    out.append("  </g>")
    return "\n".join(out)


def render_crystal_shards(p: ThemePalette, width: float, height: float) -> str:
    """Render delicate floating arctic / space glass prism facets in clear outer zones."""
    shards = [
        (width - 96, 86, "0,-11 10,3 -8,9", p.facet_light, "0.58", "7.0s"),
        (width - 54, height - 48, "0,-9 12,2 -5,10", p.facet_mid, "0.52", "8.2s"),
        (width * 0.71, 86, "0,-8 9,3 -6,8", p.cobalt, "0.24", "6.4s"),
        (width * 0.74, height - 36, "0,-8 11,1 -4,8", p.ice, "0.26", "7.6s"),
    ]
    lines: list[str] = ["  <g>"]
    for sx, sy, pts, fill, op, dur in shards:
        lines.append(
            f'    <g transform="translate({sx:.1f}, {sy:.1f})">\n'
            f'      <polygon points="{pts}" fill="{fill}" fill-opacity="{op}" stroke="{p.rim_top}" stroke-opacity="0.45" stroke-width="0.9">\n'
            f'        <animateTransform attributeName="transform" type="rotate" values="-8;8;-8" dur="{dur}" repeatCount="indefinite" />\n'
            f'      </polygon>\n'
            f'    </g>'
        )
    lines.append("  </g>")
    return "\n".join(lines)
