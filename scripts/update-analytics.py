#!/usr/bin/env python3
"""Generate assets/analytics.svg from genuine public GitHub REST API data.

Zero hardcoded or synthetic statistics: queries https://api.github.com/users/{username}
and public non-fork repositories, aggregates stars, forks, followers, and byte-weighted
language distribution, then renders an ocean-themed Grand Line Navigation Log SVG.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "SoraPewnaldo")
OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "analytics.svg"

LANG_COLORS = {
    "JavaScript": "#E7BC68",
    "TypeScript": "#167C80",
    "Python": "#F28C45",
    "CSS": "#56B4D3",
    "HTML": "#D97757",
    "Shell": "#89E051",
    "Dockerfile": "#384D54",
    "Batchfile": "#9FD1D3",
}


def fetch_json(url: str) -> dict | list:
    headers = {
        "User-Agent": "SoraPewnaldo-Analytics-Generator",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    user = fetch_json(f"https://api.github.com/users/{USERNAME}")
    repos = fetch_json(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated"
    )

    public_repos = int(user.get("public_repos", len(repos)))
    followers = int(user.get("followers", 0))
    following = int(user.get("following", 0))
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in repos)

    lang_bytes: dict[str, int] = {}
    for repo in repos:
        if repo.get("fork"):
            continue
        langs_url = repo.get("languages_url")
        if not langs_url:
            continue
        data = fetch_json(langs_url)
        for lang, count in data.items():
            lang_bytes[lang] = lang_bytes.get(lang, 0) + int(count)

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda x: x[1], reverse=True)
    top_langs = sorted_langs[:5]
    other_bytes = sum(v for _, v in sorted_langs[5:])
    if other_bytes > 0:
        top_langs.append(("Other", other_bytes))

    # Build stacked horizontal bar segments (total width = 520)
    bar_x = 0.0
    bar_width = 520.0
    bar_rects = []
    legend_items = []
    for idx, (lang, b) in enumerate(top_langs):
        pct = (b / total_bytes) * 100.0
        w = max(4.0, (b / total_bytes) * bar_width)
        color = LANG_COLORS.get(lang, "#9FD1D3")
        bar_rects.append(
            f'<rect x="{bar_x:.1f}" y="0" width="{w:.1f}" height="18" fill="{color}"/>'
        )
        bar_x += w
        col = idx % 2
        row = idx // 2
        lx = col * 265
        ly = 36 + row * 28
        legend_items.append(
            f'<g transform="translate({lx}, {ly})">'
            f'<circle cx="6" cy="-4" r="5" fill="{color}"/>'
            f'<text x="18" y="0" fill="#F5F5F0" font-size="13" class="m">{lang}</text>'
            f'<text x="242" y="0" text-anchor="end" fill="#E7BC68" font-size="13" class="m">{pct:.1f}%</text>'
            f"</g>"
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 280" width="100%" role="img" aria-label="Navigation Log — Live GitHub Metrics and Language Breakdown for {USERNAME}">
  <defs>
    <linearGradient id="anaBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#08131D"/>
      <stop offset="55%" stop-color="#0B1925"/>
      <stop offset="100%" stop-color="#123B50"/>
    </linearGradient>
    <clipPath id="barClip">
      <rect x="0" y="0" width="520" height="18" rx="9"/>
    </clipPath>
    <style>
      .h {{ font-family: 'Segoe UI', system-ui, sans-serif; font-weight: 800; letter-spacing: 2px; }}
      .n {{ font-family: 'Segoe UI', system-ui, sans-serif; font-weight: 900; }}
      .m {{ font-family: 'Cascadia Code', Consolas, monospace; font-weight: 600; }}
    </style>
  </defs>

  <rect width="1200" height="280" rx="16" fill="url(#anaBg)" stroke="#E7BC68" stroke-opacity="0.45" stroke-width="1.5"/>

  <!-- Header -->
  <text x="42" y="42" fill="#E7BC68" font-size="12" class="m">CHAPTER 05 // LOG POSE TELEMETRY (@{USERNAME})</text>
  <text x="42" y="74" fill="#F5F5F0" font-size="25" class="h">🧭 CAPTAIN'S LOG — FLEET METRICS &amp; LANGUAGES</text>
  <line x1="42" y1="90" x2="1158" y2="90" stroke="#167C80" stroke-opacity="0.55" stroke-width="1.5"/>

  <!-- Left 4 Verified Metric Cards -->
  <g transform="translate(42, 114)">
    <rect width="124" height="124" rx="12" fill="#123B50" fill-opacity="0.7" stroke="#E7BC68" stroke-opacity="0.5"/>
    <text x="62" y="54" text-anchor="middle" fill="#E7BC68" font-size="38" class="n">{public_repos}</text>
    <text x="62" y="82" text-anchor="middle" fill="#F5F5F0" font-size="12" class="m">PUBLIC</text>
    <text x="62" y="100" text-anchor="middle" fill="#9FD1D3" font-size="12" class="m">REPOS</text>
  </g>

  <g transform="translate(182, 114)">
    <rect width="124" height="124" rx="12" fill="#123B50" fill-opacity="0.7" stroke="#F28C45" stroke-opacity="0.6"/>
    <text x="62" y="54" text-anchor="middle" fill="#F28C45" font-size="38" class="n">{total_stars}</text>
    <text x="62" y="82" text-anchor="middle" fill="#F5F5F0" font-size="12" class="m">TOTAL</text>
    <text x="62" y="100" text-anchor="middle" fill="#9FD1D3" font-size="12" class="m">STARS</text>
  </g>

  <g transform="translate(322, 114)">
    <rect width="124" height="124" rx="12" fill="#123B50" fill-opacity="0.7" stroke="#167C80" stroke-opacity="0.7"/>
    <text x="62" y="54" text-anchor="middle" fill="#9FD1D3" font-size="38" class="n">{total_forks}</text>
    <text x="62" y="82" text-anchor="middle" fill="#F5F5F0" font-size="12" class="m">TOTAL</text>
    <text x="62" y="100" text-anchor="middle" fill="#9FD1D3" font-size="12" class="m">FORKS</text>
  </g>

  <g transform="translate(462, 114)">
    <rect width="124" height="124" rx="12" fill="#123B50" fill-opacity="0.7" stroke="#E7BC68" stroke-opacity="0.5"/>
    <text x="62" y="54" text-anchor="middle" fill="#F2E6C9" font-size="38" class="n">{followers}</text>
    <text x="62" y="82" text-anchor="middle" fill="#F5F5F0" font-size="12" class="m">FOLLOWERS</text>
    <text x="62" y="100" text-anchor="middle" fill="#9FD1D3" font-size="11" class="m">FOLLOWING: {following}</text>
  </g>

  <!-- Right Language Distribution Panel -->
  <g transform="translate(626, 114)">
    <text x="0" y="14" fill="#F2E6C9" font-size="13.5" class="m">MOST-USED LANGUAGES (BYTE-WEIGHTED PUBLIC REPOS)</text>
    <g transform="translate(0, 28)">
      <rect width="520" height="18" rx="9" fill="#0B1925" stroke="#167C80" stroke-width="1"/>
      <g clip-path="url(#barClip)">
        {''.join(bar_rects)}
      </g>
      <g transform="translate(0, 20)">
        {''.join(legend_items)}
      </g>
    </g>
  </g>
</svg>
"""
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(svg, encoding="utf-8")
    print(f"Generated {OUT_PATH}: repos={public_repos}, stars={total_stars}, forks={total_forks}, followers={followers}")
    for lang, b in top_langs:
        print(f"  - {lang}: {b} bytes ({(b/total_bytes)*100:.1f}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
