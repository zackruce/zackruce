#!/usr/bin/env python3
"""Generate dual-theme Liquid Glass Total GitHub Stars Showcase SVGs.

Fetches live public non-fork repositories for the configured GitHub user via the
GitHub REST API (stdlib only), computes total stars and per-repo breakdown, and
writes XML-validated animated SVGs for both Glacial Pearl Light (`assets/stars.svg`)
and Obsidian Liquid Glass Dark (`assets/stars-dark.svg`).
"""

from __future__ import annotations

import json
import math
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

from _svg_theme import (
    DARK,
    LIGHT,
    ThemePalette,
    crystal_emblem,
    glass_card,
    shared_defs,
    shared_font_css,
    validate_svg_xml,
)

GITHUB_USER = os.environ.get("GITHUB_USER", "zackruce")
OUTPUT_PATH = Path(os.environ.get("STARS_SVG_OUTPUT", "assets/stars.svg"))


def _dark_variant_path(light_path: Path) -> Path:
    explicit = os.environ.get("STARS_DARK_SVG_OUTPUT")
    if explicit:
        return Path(explicit)
    return light_path.with_name(f"{light_path.stem}-dark{light_path.suffix}")


REPO_COLORS_LIGHT: dict[str, str] = {
    "antigravity-token-guard": "#2563eb",
    "fxckstudio": "#ea580c",
    "fxckflow": "#059669",
    "erza-heart": "#7c3aed",
    "fxckmcp": "#0284c7",
    "trading-research-papers": "#d97706",
    "ai-readiness-audit": "#db2777",
    "zackruce": "#1d4ed8",
}

REPO_COLORS_DARK: dict[str, str] = {
    "antigravity-token-guard": "#38bdf8",
    "fxckstudio": "#fb923c",
    "fxckflow": "#34d399",
    "erza-heart": "#c084fc",
    "fxckmcp": "#60a5fa",
    "trading-research-papers": "#fbbf24",
    "ai-readiness-audit": "#f472b6",
    "zackruce": "#8ec5ff",
}

REPO_SHORT_NAMES: dict[str, str] = {
    "antigravity-token-guard": "token-guard",
    "trading-research-papers": "trading-papers",
    "ai-readiness-audit": "ai-audit",
}


def fetch_public_non_fork_repos(username: str) -> list[dict[str, Any]]:
    """Fetch all public non-fork owner repositories for `username`."""
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{username}-stars-showcase-generator",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    repos: list[dict[str, Any]] = []
    page = 1
    while True:
        url = (
            f"https://api.github.com/users/{username}/repos"
            f"?type=owner&per_page=100&page={page}&sort=updated"
        )
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"GitHub API HTTP {exc.code}: {body}") from exc

        if not isinstance(data, list) or not data:
            break

        for repo in data:
            if repo.get("fork") or repo.get("private"):
                continue
            repos.append(
                {
                    "name": str(repo.get("name", "")),
                    "stars": int(repo.get("stargazers_count", 0)),
                    "forks": int(repo.get("forks_count", 0)),
                }
            )

        if len(data) < 100:
            break
        page += 1

    return repos


def color_for_repo(name: str, idx: int, p: ThemePalette) -> str:
    table = REPO_COLORS_LIGHT if p.mode == "light" else REPO_COLORS_DARK
    fallback = (
        ["#2563eb", "#0284c7", "#0d9488", "#7c3aed", "#ea580c", "#d97706"]
        if p.mode == "light"
        else ["#60a5fa", "#38bdf8", "#34d399", "#c084fc", "#fb923c", "#fbbf24"]
    )
    return table.get(name.lower(), fallback[idx % len(fallback)])


def truncate_label(text: str, max_len: int = 24) -> str:
    if len(text) <= max_len:
        return text
    return text[: max_len - 3] + "..."


def render_stars_svg(username: str, repos: list[dict[str, Any]], p: ThemePalette) -> str:
    """Render deterministic, animated Liquid Glass Total GitHub Stars SVG."""
    uid = f"st_{p.mode}"
    public_count = len(repos)
    total_stars = sum(r["stars"] for r in repos)
    total_forks = sum(r["forks"] for r in repos)

    starred = sorted(
        [r for r in repos if r["stars"] > 0],
        key=lambda r: (-r["stars"], -r["forks"], r["name"].lower()),
    )
    shown = starred[:6]
    max_stars = shown[0]["stars"] if shown else 1

    row_count = max(len(shown), 1)
    row_pitch = 40
    panel_top = 74
    panel_bottom_pad = 48
    height = max(336, panel_top + row_count * row_pitch + panel_bottom_pad)
    mid_y = height / 2.0

    # Ambient glacial particles
    ambient_pts = [
        (46, 36, 1.4, 3.3, 0.0, p.cobalt),
        (140, 22, 1.1, 2.9, 0.6, p.ice),
        (284, 32, 1.5, 3.8, 1.1, p.amber),
        (444, 28, 1.4, 3.5, 1.4, p.cobalt),
        (610, 42, 1.3, 3.3, 1.9, p.teal),
        (820, 24, 1.2, 3.0, 0.3, p.ice),
        (1148, 34, 1.5, 2.8, 0.7, p.cobalt),
        (72, height - 26, 1.3, 3.4, 1.0, p.ice),
        (366, height - 28, 1.2, 3.7, 1.5, p.amber),
        (1132, height - 24, 1.3, 3.1, 0.9, p.cobalt),
    ]
    ambient_svg = "\n".join(
        f'    <circle cx="{x}" cy="{y:.1f}" r="{r}" fill="{c}" opacity="0.22">'
        f'<animate attributeName="opacity" values="0.14;0.78;0.14" dur="{dur}s" '
        f'begin="{begin}s" repeatCount="indefinite" /></circle>'
        for x, y, r, dur, begin, c in ambient_pts
    )

    # Center constellation mesh
    const_cx = 524.0
    const_cy = mid_y + 4.0
    const_nodes: list[dict[str, Any]] = []
    if shown:
        base_angles = [-125, -40, 28, 105, 165, -82]
        radii_x = [64, 78, 72, 74, 68, 84]
        radii_y = [54, 62, 58, 56, 52, 66]
        for idx, repo in enumerate(shown):
            ang = math.radians(base_angles[idx % len(base_angles)])
            nx = const_cx + math.cos(ang) * radii_x[idx % len(radii_x)]
            ny = const_cy + math.sin(ang) * radii_y[idx % len(radii_y)]
            ratio = repo["stars"] / max_stars if max_stars > 0 else 0.0
            const_nodes.append(
                {
                    "name": repo["name"],
                    "stars": repo["stars"],
                    "x": nx,
                    "y": ny,
                    "r": 5.5 + ratio * 7.5,
                    "color": color_for_repo(repo["name"], idx, p),
                }
            )

    constellation_lines: list[str] = []
    constellation_pulses: list[str] = []
    constellation_nodes_svg: list[str] = []
    node_fill = "#ffffff" if p.mode == "light" else "#0c152c"

    for i, n1 in enumerate(const_nodes):
        n2 = const_nodes[(i + 1) % len(const_nodes)] if len(const_nodes) > 1 else None
        d_spoke = f"M {const_cx:.1f} {const_cy:.1f} L {n1['x']:.1f} {n1['y']:.1f}"
        constellation_lines.append(
            f'    <path d="{d_spoke}" stroke="{n1["color"]}" '
            f'stroke-opacity="0.34" stroke-width="1.35" fill="none" stroke-dasharray="3 4" />'
        )
        dur = 2.6 + i * 0.45
        constellation_pulses.append(
            f'    <circle r="2.3" fill="{n1["color"]}">'
            f'<animateMotion dur="{dur:.2f}s" begin="{i * 0.35:.2f}s" repeatCount="indefinite" path="{d_spoke}" />'
            f'<animate attributeName="opacity" values="0;1;1;0" dur="{dur:.2f}s" '
            f'begin="{i * 0.35:.2f}s" repeatCount="indefinite" /></circle>'
        )
        if n2 is not None and len(const_nodes) > 2:
            constellation_lines.append(
                f'    <line x1="{n1["x"]:.1f}" y1="{n1["y"]:.1f}" '
                f'x2="{n2["x"]:.1f}" y2="{n2["y"]:.1f}" '
                f'stroke="{p.frame_outer}" stroke-opacity="0.24" stroke-width="1" />'
            )

        alias = REPO_SHORT_NAMES.get(n1["name"].lower(), n1["name"])
        short_lbl = escape(truncate_label(alias, 15))
        constellation_nodes_svg.append(
            f'    <g>\n'
            f'      <circle cx="{n1["x"]:.1f}" cy="{n1["y"]:.1f}" r="{n1["r"] + 6:.1f}" '
            f'fill="{n1["color"]}" opacity="0.14">\n'
            f'        <animate attributeName="r" values="{n1["r"] + 4:.1f};{n1["r"] + 9:.1f};{n1["r"] + 4:.1f}" '
            f'dur="{3.0 + i * 0.4:.1f}s" repeatCount="indefinite" />\n'
            f'      </circle>\n'
            f'      <circle cx="{n1["x"]:.1f}" cy="{n1["y"]:.1f}" r="{n1["r"]:.1f}" '
            f'fill="{node_fill}" stroke="{n1["color"]}" stroke-width="2" />\n'
            f'      <circle cx="{n1["x"]:.1f}" cy="{n1["y"]:.1f}" r="{max(2.2, n1["r"] * 0.42):.1f}" '
            f'fill="{n1["color"]}" />\n'
            f'      <text x="{n1["x"]:.1f}" y="{n1["y"] + n1["r"] + 13:.1f}" text-anchor="middle" '
            f'class="mono" font-size="9" fill="{p.ink_secondary}">{short_lbl} ({n1["stars"]})</text>\n'
            f'    </g>'
        )

    # Right column: Liquid Glass starlight bars
    bar_x = 690
    bar_max_w = 456
    bars_svg: list[str] = []
    bar_defs: list[str] = []

    for idx, repo in enumerate(shown):
        ry = panel_top + idx * row_pitch
        color = color_for_repo(repo["name"], idx, p)
        grad_id = f"{uid}_bar{idx}"
        bar_defs.append(
            f'    <linearGradient id="{grad_id}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
            f'      <stop offset="0%" stop-color="{color}" stop-opacity="0.72" />\n'
            f'      <stop offset="85%" stop-color="{color}" stop-opacity="0.98" />\n'
            f'      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.88" />\n'
            f'    </linearGradient>'
        )

        ratio = (repo["stars"] / max_stars) if max_stars > 0 else 0.0
        fill_w = max(24.0, round(ratio * bar_max_w, 1))
        pct = round((repo["stars"] / total_stars) * 100) if total_stars > 0 else 0
        repo_label = escape(truncate_label(repo["name"], 28))
        fork_note = f' &#183; {repo["forks"]} forks' if repo["forks"] > 0 else ""
        meta_text = f"{pct}%{fork_note}"
        star_text = f"&#9733; {repo['stars']}"
        begin_s = f"{idx * 0.14:.2f}s"
        shimmer_dur = f"{2.8 + idx * 0.35:.2f}s"

        bars_svg.append(
            f'  <g transform="translate({bar_x}, {ry})">\n'
            f'    <circle cx="5" cy="8" r="3.5" fill="{color}">\n'
            f'      <animate attributeName="opacity" values="0.45;1;0.45" dur="2.6s" begin="{begin_s}" repeatCount="indefinite" />\n'
            f'    </circle>\n'
            f'    <text x="16" y="12" class="disp" font-size="12.5" fill="{p.ink_primary}">{repo_label}</text>\n'
            f'    <text x="{bar_max_w - 52}" y="12" text-anchor="end" class="mono" font-size="10.5" fill="{p.ink_muted}">{meta_text}</text>\n'
            f'    <text x="{bar_max_w}" y="12" text-anchor="end" class="monoB" font-size="12.5" fill="{p.amber}">{star_text}</text>\n'
            f'    <rect x="0" y="20" width="{bar_max_w}" height="8" rx="4" fill="{p.track_bg}" stroke="{p.track_stroke}" stroke-width="0.9" />\n'
            f'    <rect x="0" y="20" width="{fill_w:.1f}" height="8" rx="4" fill="url(#{grad_id})">\n'
            f'      <animate attributeName="width" values="14;{fill_w:.1f}" dur="1.6s" begin="{begin_s}" fill="freeze" />\n'
            f'    </rect>\n'
            f'    <rect x="0" y="20" width="26" height="8" rx="4" fill="#ffffff" opacity="0.42">\n'
            f'      <animate attributeName="x" values="0;{max(0.0, fill_w - 26.0):.1f};0" dur="{shimmer_dur}" begin="{begin_s}" repeatCount="indefinite" />\n'
            f'      <animate attributeName="opacity" values="0;0.48;0" dur="{shimmer_dur}" begin="{begin_s}" repeatCount="indefinite" />\n'
            f'    </rect>\n'
            f'  </g>'
        )

    if not shown:
        bars_svg.append(
            f'  <text x="{bar_x}" y="{panel_top + 26}" class="mono" font-size="12" fill="{p.ink_muted}">'
            f'No starred repositories yet &#8212; star a repo to light up the constellation.</text>'
        )

    star_word = "STAR" if total_stars == 1 else "STARS"
    fork_word = "FORK" if total_forks == 1 else "FORKS"
    aria_label = escape(
        f"{username} Total GitHub Stars Showcase: {total_stars} total stars across {public_count} public repositories"
    )
    hero_cx = 198.0
    hero_cy = 122.0
    star_core_inner = "#ffffff" if p.mode == "light" else "#fef9c3"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {height}" width="1200" height="{height}" role="img" aria-label="{aria_label}">
  <defs>
    {shared_font_css()}
    {shared_defs(p, uid, grid_step=28)}
    <clipPath id="{uid}_clip">
      <rect x="2" y="2" width="1196" height="{height - 4}" rx="24" />
    </clipPath>
{chr(10).join(bar_defs)}
  </defs>

  <g clip-path="url(#{uid}_clip)">
    <rect x="2" y="2" width="1196" height="{height - 4}" rx="24" fill="url(#{uid}_bg)" />
    <rect x="2" y="2" width="1196" height="{height - 4}" fill="url(#{uid}_grid)" />
    <circle cx="200" cy="130" r="210" fill="url(#{uid}_orbA)" />
    <circle cx="530" cy="{mid_y:.1f}" r="185" fill="url(#{uid}_orbB)" />
    <circle cx="960" cy="110" r="215" fill="url(#{uid}_orbC)" />
    {ambient_svg}

    <!-- Frosted Sub-Panels for 3 Architectural Zones -->
{glass_card(18, 18, 356, height - 36, 20, uid, p, accent=p.cobalt)}
{glass_card(390, 18, 266, height - 36, 20, uid, p, accent=p.ice, shadow=False)}
{glass_card(672, 18, 510, height - 36, 20, uid, p, accent=p.cobalt)}

    <!-- LEFT HERO: Orbital Core & Total Stars Counter -->
    <g>
      <rect x="34" y="34" width="182" height="24" rx="12" fill="{p.pill_fill}" fill-opacity="{p.pill_op}" stroke="{p.pill_stroke}" stroke-opacity="{p.pill_stroke_op}" stroke-width="1" />
      <circle cx="48" cy="46" r="3.8" fill="{p.emerald}">
        <animate attributeName="opacity" values="0.35;1;0.35" dur="1.9s" repeatCount="indefinite" />
      </circle>
      <text x="60" y="50" class="monoB" font-size="9.5" fill="{p.ink_secondary}" letter-spacing="0.9">LIVE &#183; AUTO-SYNCED</text>

      <g transform="translate({hero_cx:.1f}, {hero_cy:.1f})">
        <circle cx="0" cy="0" r="52" fill="none" stroke="{p.cobalt}" stroke-opacity="0.22" stroke-width="1.1" stroke-dasharray="4 5" />
        <circle cx="0" cy="0" r="38" fill="none" stroke="{p.amber}" stroke-opacity="0.45" stroke-width="1.3" stroke-dasharray="7 4" />
        <g>
          <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="14s" repeatCount="indefinite" />
          <circle cx="52" cy="0" r="3.8" fill="{p.cobalt}" />
          <circle cx="-52" cy="0" r="3.0" fill="{p.ice}" />
        </g>
        <g>
          <animateTransform attributeName="transform" type="rotate" from="360 0 0" to="0 0 0" dur="9s" repeatCount="indefinite" />
          <circle cx="0" cy="-38" r="3.2" fill="{p.emerald}" />
        </g>
        <g filter="url(#{uid}_glow)">
          <polygon points="0,-22 6.2,-7.5 21.8,-6.8 9.8,3.2 14.0,18.4 0,9.8 -14.0,18.4 -9.8,3.2 -21.8,-6.8 -6.2,-7.5" fill="{p.amber}">
            <animateTransform attributeName="transform" type="scale" values="0.96;1.05;0.96" dur="3.4s" repeatCount="indefinite" />
          </polygon>
          <polygon points="0,-11.5 3.3,-4.0 11.4,-3.6 5.2,1.6 7.4,9.6 0,5.2 -7.4,9.6 -5.2,1.6 -11.4,-3.6 -3.3,-4.0" fill="{star_core_inner}" opacity="0.9" />
        </g>
      </g>

      <text x="{hero_cx:.1f}" y="232" text-anchor="middle" class="heroTitle" font-size="54" fill="url(#{uid}_titleGrad)">{total_stars}</text>
      <text x="{hero_cx:.1f}" y="253" text-anchor="middle" class="monoB" font-size="11.5" fill="{p.cobalt}" letter-spacing="2.2">TOTAL GITHUB {star_word}</text>

      <rect x="34" y="272" width="154" height="28" rx="14" fill="{p.pill_fill}" fill-opacity="{p.pill_op}" stroke="{p.pill_stroke}" stroke-opacity="{p.pill_stroke_op}" stroke-width="1" />
      <text x="111" y="290" text-anchor="middle" class="monoB" font-size="10" fill="{p.cobalt}">{len(starred)} STARRED REPOS</text>

      <rect x="202" y="272" width="154" height="28" rx="14" fill="{p.pill_fill}" fill-opacity="{p.pill_op}" stroke="{p.pill_stroke}" stroke-opacity="{p.pill_stroke_op}" stroke-width="1" />
      <text x="279" y="290" text-anchor="middle" class="monoB" font-size="10" fill="{p.ink_secondary}">{total_forks} TOTAL {fork_word}</text>
    </g>

    <!-- CENTER: Architectural Star Constellation -->
    <g>
      <text x="523" y="42" text-anchor="middle" class="monoB" font-size="10.5" fill="{p.ink_muted}" letter-spacing="1.5">STAR CONSTELLATION</text>
{chr(10).join(constellation_lines)}
{chr(10).join(constellation_pulses)}
{crystal_emblem(const_cx, const_cy, 18.0, uid, p)}
{chr(10).join(constellation_nodes_svg)}
      <text x="523" y="{height - 30}" text-anchor="middle" class="mono" font-size="9.5" fill="{p.ink_muted}">@{escape(username)} &#183; {public_count} public repos</text>
    </g>

    <!-- RIGHT: Liquid Glass Telemetry Breakdown -->
    <g>
      <text x="{bar_x}" y="42" class="monoB" font-size="10.5" fill="{p.cobalt}" letter-spacing="1.4">STARLIGHT BREAKDOWN BY REPOSITORY</text>
      <text x="{bar_x + bar_max_w}" y="42" text-anchor="end" class="mono" font-size="10" fill="{p.ink_muted}">SHARE &#183; STARS</text>
      <line x1="{bar_x}" y1="53" x2="{bar_x + bar_max_w}" y2="53" stroke="{p.frame_outer}" stroke-opacity="{p.frame_outer_op}" stroke-width="1" />
{chr(10).join(bars_svg)}
      <text x="{bar_x}" y="{height - 30}" class="sub" font-size="10.5" fill="{p.ink_muted}">Refreshed automatically every 6h via GitHub Actions from live public non-fork repos</text>
    </g>
  </g>

  <rect x="2" y="2" width="1196" height="{height - 4}" rx="24" fill="none" stroke="url(#{uid}_rim)" stroke-width="1.6" />
</svg>
'''


def main() -> int:
    repos = fetch_public_non_fork_repos(GITHUB_USER)
    total_stars = sum(r["stars"] for r in repos)
    total_forks = sum(r["forks"] for r in repos)

    light_svg = render_stars_svg(GITHUB_USER, repos, LIGHT)
    dark_svg = render_stars_svg(GITHUB_USER, repos, DARK)
    validate_svg_xml(light_svg)
    validate_svg_xml(dark_svg)

    dark_path = _dark_variant_path(OUTPUT_PATH)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(light_svg, encoding="utf-8", newline="\n")
    dark_path.write_text(dark_svg, encoding="utf-8", newline="\n")

    print(
        f"Generated {OUTPUT_PATH} & {dark_path} for @{GITHUB_USER}: "
        f"{total_stars} total stars, {total_forks} total forks across {len(repos)} public non-fork repos."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
