#!/usr/bin/env python3
"""Generate an animated dark-mode Total GitHub Stars Showcase SVG for zackruce/zackruce.

Fetches live public non-fork repositories for the configured GitHub user via the
GitHub REST API (stdlib only), computes total stars and per-repo breakdown,
renders an XML-validated animated SVG (`assets/stars.svg`), and writes it only
after strict XML validation passes.
"""

from __future__ import annotations

import json
import math
import os
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

GITHUB_USER = os.environ.get("GITHUB_USER", "zackruce")
OUTPUT_PATH = Path(os.environ.get("STARS_SVG_OUTPUT", "assets/stars.svg"))

# Signature accent colors matching zackruce/zackruce profile theme
REPO_COLORS: dict[str, str] = {
    "antigravity-token-guard": "#38bdf8",
    "fxckstudio": "#f97316",
    "fxckflow": "#10b981",
    "erza-heart": "#a855f7",
    "fxckmcp": "#34d399",
    "trading-research-papers": "#fbbf24",
    "ai-readiness-audit": "#ec4899",
    "zackruce": "#60a5fa",
}

FALLBACK_PALETTE = [
    "#38bdf8",
    "#f97316",
    "#10b981",
    "#a855f7",
    "#fbbf24",
    "#ec4899",
    "#22d3ee",
    "#818cf8",
]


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


REPO_SHORT_NAMES: dict[str, str] = {
    "antigravity-token-guard": "token-guard",
    "trading-research-papers": "trading-papers",
    "ai-readiness-audit": "ai-audit",
}


def color_for_repo(name: str, idx: int) -> str:
    return REPO_COLORS.get(name.lower(), FALLBACK_PALETTE[idx % len(FALLBACK_PALETTE)])


def truncate_label(text: str, max_len: int = 24) -> str:
    if len(text) <= max_len:
        return text
    return text[: max_len - 3] + "..."


def render_stars_svg(username: str, repos: list[dict[str, Any]]) -> str:
    """Render deterministic, animated dark-mode Total GitHub Stars SVG."""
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
    row_pitch = 38
    panel_top = 64
    panel_bottom_pad = 44
    height = max(316, panel_top + row_count * row_pitch + panel_bottom_pad)
    mid_y = height / 2.0

    # Ambient twinkling starfield coordinates (deterministic)
    ambient_stars = [
        (46, 36, 1.3, 3.1, 0.0, "#e2e8f0"),
        (118, 22, 1.0, 2.7, 0.6, "#38bdf8"),
        (264, 30, 1.5, 3.8, 1.1, "#fbbf24"),
        (372, 46, 1.2, 2.9, 0.4, "#c084fc"),
        (444, 28, 1.4, 3.5, 1.4, "#38bdf8"),
        (558, 24, 1.1, 2.6, 0.8, "#fbbf24"),
        (634, 42, 1.3, 3.3, 1.9, "#34d399"),
        (780, 22, 1.1, 3.0, 0.3, "#e2e8f0"),
        (930, 28, 1.4, 3.6, 1.2, "#38bdf8"),
        (1148, 34, 1.5, 2.8, 0.7, "#fbbf24"),
        (72, height - 28, 1.2, 3.4, 1.0, "#a855f7"),
        (216, height - 22, 1.4, 2.9, 0.2, "#38bdf8"),
        (366, height - 30, 1.1, 3.7, 1.5, "#fbbf24"),
        (488, height - 26, 1.3, 3.2, 0.5, "#34d399"),
        (612, height - 22, 1.2, 2.8, 1.3, "#e2e8f0"),
        (1132, height - 26, 1.3, 3.1, 0.9, "#c084fc"),
    ]

    ambient_svg = "\n".join(
        f'    <circle cx="{x}" cy="{y:.1f}" r="{r}" fill="{c}" opacity="0.25">'
        f'<animate attributeName="opacity" values="0.15;0.95;0.15" dur="{dur}s" '
        f'begin="{begin}s" repeatCount="indefinite" /></circle>'
        for x, y, r, dur, begin, c in ambient_stars
    )

    # Center constellation visualizer (x: 404..646, y: 54..height-34)
    const_cx = 524.0
    const_cy = mid_y + 4.0
    const_nodes: list[dict[str, Any]] = []
    if shown:
        # Place #1 repo prominently near upper-center-left, others in a balanced orbital arc
        base_angles = [-125, -40, 28, 105, 165, -82]
        radii_x = [64, 78, 72, 74, 68, 84]
        radii_y = [54, 62, 58, 56, 52, 66]
        for idx, repo in enumerate(shown):
            ang = math.radians(base_angles[idx % len(base_angles)])
            nx = const_cx + math.cos(ang) * radii_x[idx % len(radii_x)]
            ny = const_cy + math.sin(ang) * radii_y[idx % len(radii_y)]
            ratio = repo["stars"] / max_stars if max_stars > 0 else 0.0
            node_r = 5.5 + ratio * 7.5
            const_nodes.append(
                {
                    "name": repo["name"],
                    "stars": repo["stars"],
                    "x": nx,
                    "y": ny,
                    "r": node_r,
                    "color": color_for_repo(repo["name"], idx),
                }
            )

    constellation_lines = []
    constellation_pulses = []
    constellation_nodes_svg = []

    # Connect adjacent constellation nodes for a star-map mesh
    for i in range(len(const_nodes)):
        n1 = const_nodes[i]
        n2 = const_nodes[(i + 1) % len(const_nodes)] if len(const_nodes) > 1 else None
        # Spoke from central star hub to node
        path_id = f"spoke{i}"
        d_spoke = f"M {const_cx:.1f} {const_cy:.1f} L {n1['x']:.1f} {n1['y']:.1f}"
        constellation_lines.append(
            f'    <path id="{path_id}" d="{d_spoke}" stroke="{n1["color"]}" '
            f'stroke-opacity="0.34" stroke-width="1.3" fill="none" stroke-dasharray="3 4" />'
        )
        dur = 2.6 + i * 0.45
        constellation_pulses.append(
            f'    <circle r="2.2" fill="{n1["color"]}" filter="url(#softGlow)">'
            f'<animateMotion dur="{dur:.2f}s" begin="{i * 0.35:.2f}s" repeatCount="indefinite">'
            f'<mpath href="#{path_id}" /></animateMotion>'
            f'<animate attributeName="opacity" values="0;1;1;0" dur="{dur:.2f}s" '
            f'begin="{i * 0.35:.2f}s" repeatCount="indefinite" /></circle>'
        )
        if n2 is not None and len(const_nodes) > 2:
            constellation_lines.append(
                f'    <line x1="{n1["x"]:.1f}" y1="{n1["y"]:.1f}" '
                f'x2="{n2["x"]:.1f}" y2="{n2["y"]:.1f}" '
                f'stroke="#475569" stroke-opacity="0.28" stroke-width="1" />'
            )

        # Glowing node with outer pulsing ring and star count label
        alias = REPO_SHORT_NAMES.get(n1["name"].lower(), n1["name"])
        short_lbl = escape(truncate_label(alias, 15))
        constellation_nodes_svg.append(
            f'    <g>\n'
            f'      <circle cx="{n1["x"]:.1f}" cy="{n1["y"]:.1f}" r="{n1["r"] + 6:.1f}" '
            f'fill="{n1["color"]}" opacity="0.14">\n'
            f'        <animate attributeName="r" values="{n1["r"] + 4:.1f};{n1["r"] + 9:.1f};{n1["r"] + 4:.1f}" '
            f'dur="{3.0 + i * 0.4:.1f}s" repeatCount="indefinite" />\n'
            f'        <animate attributeName="opacity" values="0.10;0.26;0.10" '
            f'dur="{3.0 + i * 0.4:.1f}s" repeatCount="indefinite" />\n'
            f'      </circle>\n'
            f'      <circle cx="{n1["x"]:.1f}" cy="{n1["y"]:.1f}" r="{n1["r"]:.1f}" '
            f'fill="#0b1222" stroke="{n1["color"]}" stroke-width="2" filter="url(#softGlow)" />\n'
            f'      <circle cx="{n1["x"]:.1f}" cy="{n1["y"]:.1f}" r="{max(2.2, n1["r"] * 0.42):.1f}" '
            f'fill="{n1["color"]}" />\n'
            f'      <text x="{n1["x"]:.1f}" y="{n1["y"] + n1["r"] + 13:.1f}" text-anchor="middle" '
            f'class="mono" font-size="9" fill="#cbd5e1">{short_lbl} ({n1["stars"]})</text>\n'
            f'    </g>'
        )

    # Right panel: proportional glowing starlight bars
    bar_x = 690
    bar_max_w = 456
    bars_svg: list[str] = []
    bar_defs: list[str] = []

    for idx, repo in enumerate(shown):
        ry = panel_top + idx * row_pitch
        color = color_for_repo(repo["name"], idx)
        grad_id = f"barGrad{idx}"
        bar_defs.append(
            f'    <linearGradient id="{grad_id}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
            f'      <stop offset="0%" stop-color="{color}" stop-opacity="0.55" />\n'
            f'      <stop offset="70%" stop-color="{color}" stop-opacity="0.95" />\n'
            f'      <stop offset="100%" stop-color="#fef08a" stop-opacity="1" />\n'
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
            f'    <text x="16" y="12" class="repoName" font-size="12.5" fill="#f1f5f9">{repo_label}</text>\n'
            f'    <text x="{bar_max_w - 52}" y="12" text-anchor="end" class="mono" font-size="10.5" fill="#94a3b8">{meta_text}</text>\n'
            f'    <text x="{bar_max_w}" y="12" text-anchor="end" class="starNum" font-size="12.5" fill="#fbbf24">{star_text}</text>\n'
            f'    <rect x="0" y="20" width="{bar_max_w}" height="8" rx="4" fill="#131d33" stroke="#1e293b" stroke-width="0.9" />\n'
            f'    <rect x="0" y="20" width="{fill_w:.1f}" height="8" rx="4" fill="url(#{grad_id})" filter="url(#softGlow)">\n'
            f'      <animate attributeName="width" values="14;{fill_w:.1f}" dur="1.6s" begin="{begin_s}" fill="freeze" />\n'
            f'    </rect>\n'
            f'    <rect x="0" y="20" width="26" height="8" rx="4" fill="#ffffff" opacity="0.28">\n'
            f'      <animate attributeName="x" values="0;{max(0.0, fill_w - 26.0):.1f};0" dur="{shimmer_dur}" begin="{begin_s}" repeatCount="indefinite" />\n'
            f'      <animate attributeName="opacity" values="0;0.42;0" dur="{shimmer_dur}" begin="{begin_s}" repeatCount="indefinite" />\n'
            f'    </rect>\n'
            f'  </g>'
        )

    if not shown:
        bars_svg.append(
            f'  <text x="{bar_x}" y="{panel_top + 26}" class="mono" font-size="12" fill="#94a3b8">'
            f'No starred repositories yet &#8212; star a repo to light up the constellation.</text>'
        )

    star_word = "STAR" if total_stars == 1 else "STARS"
    fork_word = "FORK" if total_forks == 1 else "FORKS"
    aria_label = escape(
        f"{username} Total GitHub Stars Showcase: {total_stars} total stars across {public_count} public repositories"
    )

    # Left hero center coordinates
    hero_cx = 198.0
    hero_cy = 114.0

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {height}" width="1200" height="{height}" role="img" aria-label="{aria_label}">
  <defs>
    <style><![CDATA[
      .titleNum {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; font-weight: 900; }}
      .repoName {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; font-weight: 700; }}
      .starNum {{ font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace; font-weight: 800; }}
      .mono {{ font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace; font-weight: 600; }}
      .sub {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; font-weight: 500; }}
    ]]></style>

    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050816" />
      <stop offset="50%" stop-color="#0b1224" />
      <stop offset="100%" stop-color="#070b18" />
    </linearGradient>

    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.65">
        <animate attributeName="stop-color" values="#fbbf24;#38bdf8;#a855f7;#fbbf24" dur="9s" repeatCount="indefinite" />
      </stop>
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.55">
        <animate attributeName="stop-color" values="#38bdf8;#a855f7;#34d399;#38bdf8" dur="9s" repeatCount="indefinite" />
      </stop>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0.65">
        <animate attributeName="stop-color" values="#a855f7;#34d399;#fbbf24;#a855f7" dur="9s" repeatCount="indefinite" />
      </stop>
    </linearGradient>

    <linearGradient id="goldNumGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fef08a">
        <animate attributeName="stop-color" values="#fef08a;#fbbf24;#38bdf8;#fef08a" dur="6s" repeatCount="indefinite" />
      </stop>
      <stop offset="55%" stop-color="#fbbf24">
        <animate attributeName="stop-color" values="#fbbf24;#f97316;#c084fc;#fbbf24" dur="6s" repeatCount="indefinite" />
      </stop>
      <stop offset="100%" stop-color="#f8fafc">
        <animate attributeName="stop-color" values="#f8fafc;#fef08a;#34d399;#f8fafc" dur="6s" repeatCount="indefinite" />
      </stop>
    </linearGradient>

    <radialGradient id="orbGold" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.28" />
      <stop offset="100%" stop-color="#fbbf24" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="orbCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="orbPurple" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#a855f7" stop-opacity="0.24" />
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0" />
    </radialGradient>

    <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="#334155" opacity="0.32" />
    </pattern>

    <filter id="softGlow" x="-35%" y="-35%" width="170%" height="170%">
      <feGaussianBlur stdDeviation="2.6" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <filter id="starCoreGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

{chr(10).join(bar_defs)}
  </defs>

  <!-- Main Dark Frame -->
  <rect x="1" y="1" width="1198" height="{height - 2}" rx="20" fill="url(#bgGrad)" stroke="url(#borderGrad)" stroke-width="1.6" />
  <rect x="2" y="2" width="1196" height="{height - 4}" rx="19" fill="url(#dotGrid)" opacity="0.55" />

  <!-- Breathing Aurora Orbs -->
  <circle cx="200" cy="132" r="185" fill="url(#orbGold)">
    <animate attributeName="r" values="170;205;170" dur="7.5s" repeatCount="indefinite" />
  </circle>
  <circle cx="530" cy="{mid_y:.1f}" r="165" fill="url(#orbPurple)">
    <animate attributeName="r" values="150;185;150" dur="8.5s" repeatCount="indefinite" />
  </circle>
  <circle cx="960" cy="110" r="190" fill="url(#orbCyan)">
    <animate attributeName="r" values="175;210;175" dur="9.2s" repeatCount="indefinite" />
  </circle>

  <!-- Twinkling Ambient Starfield -->
  <g>
{ambient_svg}
  </g>

  <!-- Section Dividers -->
  <line x1="388" y1="28" x2="388" y2="{height - 28}" stroke="#1e293b" stroke-width="1.2" stroke-dasharray="4 4" />
  <line x1="664" y1="28" x2="664" y2="{height - 28}" stroke="#1e293b" stroke-width="1.2" stroke-dasharray="4 4" />

  <!-- LEFT HERO: Orbital Star Core & Total Stars Counter -->
  <g>
    <!-- Top Live Pill -->
    <rect x="26" y="22" width="168" height="24" rx="12" fill="#0d172a" stroke="#1e293b" stroke-width="1.1" />
    <circle cx="42" cy="34" r="3.8" fill="#10b981">
      <animate attributeName="opacity" values="0.35;1;0.35" dur="1.9s" repeatCount="indefinite" />
    </circle>
    <text x="53" y="38" class="mono" font-size="9.8" fill="#cbd5e1" letter-spacing="0.8">LIVE &#183; AUTO-SYNCED</text>

    <!-- Concentric Orbital Rings -->
    <g transform="translate({hero_cx:.1f}, {hero_cy:.1f})">
      <circle cx="0" cy="0" r="56" fill="none" stroke="#334155" stroke-width="1" stroke-dasharray="3 5" opacity="0.7" />
      <circle cx="0" cy="0" r="40" fill="none" stroke="#fbbf24" stroke-opacity="0.38" stroke-width="1.2" stroke-dasharray="6 4" />

      <!-- Outer Orbiting Satellites -->
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="14s" repeatCount="indefinite" />
        <circle cx="56" cy="0" r="4" fill="#38bdf8" filter="url(#softGlow)" />
        <circle cx="-56" cy="0" r="3" fill="#a855f7" filter="url(#softGlow)" />
      </g>

      <!-- Inner Counter-Orbiting Satellite -->
      <g>
        <animateTransform attributeName="transform" type="rotate" from="360 0 0" to="0 0 0" dur="9s" repeatCount="indefinite" />
        <circle cx="0" cy="-40" r="3.4" fill="#34d399" filter="url(#softGlow)" />
      </g>

      <!-- Glowing Core 5-Point Star -->
      <g filter="url(#starCoreGlow)">
        <polygon points="0,-24 6.8,-8.2 23.8,-7.4 10.6,3.4 15.2,20.0 0,10.6 -15.2,20.0 -10.6,3.4 -23.8,-7.4 -6.8,-8.2" fill="#fbbf24">
          <animateTransform attributeName="transform" type="scale" values="0.96;1.06;0.96" dur="3.4s" repeatCount="indefinite" />
        </polygon>
        <polygon points="0,-13 3.7,-4.5 13,-4.0 5.8,1.9 8.2,10.8 0,5.8 -8.2,10.8 -5.8,1.9 -13,-4.0 -3.7,-4.5" fill="#fef9c3" opacity="0.9" />
      </g>
    </g>

    <!-- Prominent Total Stars Counter -->
    <text x="{hero_cx:.1f}" y="226" text-anchor="middle" class="titleNum" font-size="56" fill="url(#goldNumGrad)" filter="url(#softGlow)">{total_stars}</text>
    <text x="{hero_cx:.1f}" y="248" text-anchor="middle" class="mono" font-size="12.5" fill="#fbbf24" letter-spacing="2.4">TOTAL GITHUB {star_word}</text>

    <!-- Summary Telemetry Pills -->
    <rect x="34" y="266" width="154" height="28" rx="8" fill="#0d172a" stroke="#1e293b" stroke-width="1.1" />
    <text x="111" y="284" text-anchor="middle" class="mono" font-size="10.5" fill="#38bdf8">{len(starred)} STARRED REPOS</text>

    <rect x="200" y="266" width="154" height="28" rx="8" fill="#0d172a" stroke="#1e293b" stroke-width="1.1" />
    <text x="277" y="284" text-anchor="middle" class="mono" font-size="10.5" fill="#a855f7">{total_forks} TOTAL {fork_word}</text>
  </g>

  <!-- CENTER: Animated Star Constellation Network -->
  <g>
    <text x="524" y="38" text-anchor="middle" class="mono" font-size="10.5" fill="#94a3b8" letter-spacing="1.6">STAR CONSTELLATION</text>
{chr(10).join(constellation_lines)}
{chr(10).join(constellation_pulses)}
    <!-- Central Constellation Hub -->
    <circle cx="{const_cx:.1f}" cy="{const_cy:.1f}" r="14" fill="#fbbf24" opacity="0.14">
      <animate attributeName="r" values="12;18;12" dur="3.6s" repeatCount="indefinite" />
    </circle>
    <circle cx="{const_cx:.1f}" cy="{const_cy:.1f}" r="6.5" fill="#0b1222" stroke="#fbbf24" stroke-width="2" />
    <circle cx="{const_cx:.1f}" cy="{const_cy:.1f}" r="2.8" fill="#fef08a" />
{chr(10).join(constellation_nodes_svg)}
    <text x="524" y="{height - 18}" text-anchor="middle" class="mono" font-size="9.5" fill="#64748b">@{escape(username)} &#183; {public_count} public repos</text>
  </g>

  <!-- RIGHT: Proportional Glowing Starlight Bars -->
  <g>
    <text x="{bar_x}" y="38" class="mono" font-size="10.5" fill="#38bdf8" letter-spacing="1.5">STARLIGHT BREAKDOWN BY REPOSITORY</text>
    <text x="{bar_x + bar_max_w}" y="38" text-anchor="end" class="mono" font-size="10" fill="#64748b">SHARE &#183; STARS</text>
    <line x1="{bar_x}" y1="48" x2="{bar_x + bar_max_w}" y2="48" stroke="#1e293b" stroke-width="1" />
{chr(10).join(bars_svg)}
    <text x="{bar_x}" y="{height - 18}" class="sub" font-size="10.5" fill="#64748b">Refreshed automatically every 6h via GitHub Actions from live public non-fork repos</text>
  </g>
</svg>
'''
    return svg


def validate_xml(svg_text: str) -> None:
    """Strictly parse SVG as XML to guarantee GitHub renders it cleanly."""
    try:
        ET.fromstring(svg_text.encode("utf-8"))
    except ET.ParseError as exc:
        raise RuntimeError(f"Generated SVG failed XML validation: {exc}") from exc


def main() -> int:
    repos = fetch_public_non_fork_repos(GITHUB_USER)
    total_stars = sum(r["stars"] for r in repos)
    total_forks = sum(r["forks"] for r in repos)

    svg = render_stars_svg(GITHUB_USER, repos)
    validate_xml(svg)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(svg, encoding="utf-8", newline="\n")

    print(
        f"Generated {OUTPUT_PATH} for @{GITHUB_USER}: "
        f"{total_stars} total stars, {total_forks} total forks across {len(repos)} public non-fork repos."
    )
    for r in sorted(repos, key=lambda x: (-x["stars"], x["name"].lower())):
        if r["stars"] > 0:
            print(f"  - {r['name']}: {r['stars']} stars ({r['forks']} forks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
