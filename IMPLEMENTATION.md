# SoraPewnaldo — Grand Line GitHub Profile Implementation & Deployment Guide

## 1. Verified GitHub & Portfolio Inventory

Inspected from public GitHub API (`https://api.github.com/users/SoraPewnaldo`) and verified live portfolio source (`https://www.sorapew.tech` / `SoraPewnaldo/ayush-portfolio`).

### Account Metadata
- **Username**: `SoraPewnaldo`
- **Profile URL**: `https://github.com/SoraPewnaldo`
- **Name**: Ayush Dakwal (GitHub display name: `Somra`)
- **Education**: B.Tech Computer Science and Engineering (Cybersecurity), NIIT University (2023–2027)
- **Location**: India
- **Email**: `ayush.dakwal23@st.niituniversity.in`
- **Portfolio**: `https://www.sorapew.tech`
- **LinkedIn**: `https://www.linkedin.com/in/ayush-dakwal/`
- **Public Repositories (at inspection)**: 7
- **Followers / Following (at inspection)**: 0 / 0

### Verified Project Inventory

| Project | Category | Public GitHub Repo | Live / Docs Link | Stars / Forks | Verified Tech & Key Facts |
|---|---|---|---|---|---|
| **Automated Vulnerability Assessment Platform (AVAP)** | Security Engineering | [Automated-Vulnerability-Assessment-Platform](https://github.com/SoraPewnaldo/Automated-Vulnerability-Assessment-Platform) | [Live App](https://automated-vulnerability-assessment.vercel.app) · [Swagger Docs](https://automated-vulnerability-assessment.onrender.com/api-docs/) | 0★ / 3⑂ | React 18, Vite 5.4, Tailwind CSS 3.3, Node.js, Express 4.18, MongoDB 7.0, Redis 7.2, Bull Queue, Docker, Jenkins, Kubernetes, Jest, Supertest, Selenium. 7 native plugins (headers, TLS/SSL, cookies, dotfiles/disclosures, TCP ports, SQLi, reflected XSS), 0–100 explainable Risk Posture Index, XSS-sanitized HTML audit reports, JWT + Google OAuth 2.0. |
| **ZeroIAM (Zero Trust Architecture Platform)** | Security Engineering | [Zero-trust](https://github.com/SoraPewnaldo/Zero-trust) | — | 0★ / 0⑂ | React/Vite, Tailwind CSS, Node.js, Express, MongoDB, Python (Flask), OSQuery, Nmap, Docker, GitHub Actions, Jenkins, AWS EC2. NIST SP 800-207 PEP/PDP architecture, real-time OS/device posture checks, 0–100 Trust Score, Allow/MFA/Block enforcement, immutable audit logs. |
| **Security Studio** | Security Engineering | [Security-Studio](https://github.com/SoraPewnaldo/Security-Studio) | — | 0★ / 0⑂ | TypeScript, React, Vite, Node.js, Express, SQLite (Prisma), Node.js `vm` plugin sandbox. Verified v1.2.0 README: **39 specialized client-side tools**, **4 bundled Security Playbooks**, built-in HTTP Client with auto-detection, offline-first local SQLite history. |
| **CyberXP** | Security Engineering / Developer Tools | [cyberxp](https://github.com/SoraPewnaldo/cyberxp) | — | 3★ / 0⑂ | React, Express, PostgreSQL (Supabase), 3D Spline UI. "Duolingo for Cybersecurity": TryHackMe progress tracker (483 rooms), XP & leveling, streaks, 50+ achievements, Knowledge Percentage internship-readiness score, interactive skill tree, cheat sheets. |
| **FORENSIC-AI (Deepfake Video Detection)** | AI & Digital Forensics | *Not public on GitHub (`404` verified)* | [Portfolio Academic Archive](https://www.sorapew.tech/folder/academic) | — | Python, PyTorch, Vision Transformers (ViT-Base, 12 attention blocks), MTCNN face detection, Transfer Learning, Likelihood Ratio Calibration. Tested on FaceForensics++ (99.12% AUC / 6.62% EER), Celeb-DF V2 (97.31% AUC / 8.60% EER), WildDeepfake (90.60% AUC / 16.49% EER), DFDC; evaluated with AUC, EER, CLLR, HTER. |
| **Gmail Campaigner** | Developer Tools | [Gmail-Campaigner](https://github.com/SoraPewnaldo/Gmail-Campaigner) | — | 4★ / 1⑂ | Python 3.9+, Google Gmail API, Google Apps Script, CSV, HTML. Personalized HTML email outreach from CSV leads, `{{first_name}}` placeholders, random template rotation, configurable delays, optional open tracking & unsubscribe workflow. |
| **Smart Fitness and Exercise Tracker** | Web Development | *Not public on GitHub* | [Portfolio Academic Archive](https://www.sorapew.tech/folder/academic) | — | HTML, CSS, Java (OOP), JavaScript, Next.js, MySQL, JDBC, IoT sensor integration, real-time data handling, and state machine validation. |
| **Ayush Portfolio (`sorapew.tech`)** | Web Development | [ayush-portfolio](https://github.com/SoraPewnaldo/ayush-portfolio) | [www.sorapew.tech](https://www.sorapew.tech) | 0★ / 0⑂ | React, Vite, Tailwind CSS, JavaScript. Desktop-OS-inspired portfolio showcasing academic research, interactive Trust Engine simulator, design studio, and extracurriculars. |

*Excluded*: `green-graph-prank` (empty utility/prank repository, excluded from featured showcase).

### Verified Achievements & Certifications
- **1st Prize**: Theatre Competition at GD Goenka University
- **2nd Prize**: Nukkad Natak Competition at Malaviya National Institute of Technology (MNIT), Jaipur
- **2nd Prize**: Nukkad Natak Competition at The LNM Institute of Information Technology (LNMIIT), Jaipur
- **2nd Prize**: Nukkad Natak Competition at BML Munjal University
- **Leadership**: Secretary of Rangmanch NU (Official Dramatics Society, NIIT University)
- **Certifications (Portfolio verified)**: Cisco Networking Academy — Cybersecurity Virtual Internship Program (2026), Cybersecurity Essentials, Exploring Networking with Cisco Packet Tracer.

---

## 2. Repository Structure & Asset Architecture

```text
SoraPewnaldo/
├── README.md
├── IMPLEMENTATION.md
├── .github/
│   └── workflows/
│       └── profile-3d.yml
├── scripts/
│   ├── update-analytics.py
│   └── validate-assets.py
└── assets/
    ├── hero.svg
    ├── wanted-poster.svg
    ├── crew.svg
    ├── tech-orbit.svg
    ├── projects.svg
    ├── proj-avap.svg
    ├── proj-forensic.svg
    ├── proj-zeroiam.svg
    ├── proj-studio.svg
    ├── proj-cyberxp.svg
    ├── proj-gmail.svg
    ├── proj-fitness.svg
    ├── analytics.svg
    ├── treasure-map.svg
    ├── connect.svg
    ├── character.png
    ├── character-full.png
    ├── char-security.png
    ├── char-forensics.png
    └── char-footer.png
```

### GitHub README Compatibility Notes
- **Zero JavaScript in SVGs**: All animations use pure SVG SMIL (`<animate>`, `<animateTransform>`) and CSS `@keyframes` safe for GitHub's `camo` / `<img>` rendering pipeline.
- **Self-Contained SVGs**: No SVG references external `.png` files via `<image href=...>` (which browsers block inside `<img>` tags); instead, transparent RGBA `.png` character illustrations are embedded natively in `README.md` HTML tables alongside the SVGs.
- **Live Analytics**: `github-readme-stats.vercel.app` returned `503` and `github-readme-activity-graph.vercel.app` returned `402` during inspection, so they were omitted in favor of working services (`streak-stats.demolab.com`, `ghchart.rshah.org`, `shields.io`, `komarev.com`) plus `scripts/update-analytics.py`, which generates `assets/analytics.svg` from genuine GitHub REST API data.

---

## 3. Validation Summary

- **Asset & Schema Validator (`python scripts/validate-assets.py`)**:
  - Validated all 15 SVG files in `assets/` (valid XML, `viewBox` present, no `<script>` / `javascript:` / event handlers / `<foreignObject>`).
  - Validated all 5 PNG files in `assets/` (RGBA with true transparent exterior backgrounds, optimized web sizes).
  - Validated all 20 local `./assets/...` references and `alt` attributes in `README.md`.
  - Validated `.github/workflows/profile-3d.yml` schema (`yoshi389111/github-profile-3d-contrib@latest`, `permissions: contents: write`, `secrets.GITHUB_TOKEN`, `${{ github.repository_owner }}`, daily cron + `workflow_dispatch`, zero hardcoded tokens).
- **External Links Check**: All GitHub repository URLs, Vercel live demo, Render Swagger docs, `www.sorapew.tech`, `ghchart.rshah.org`, `streak-stats.demolab.com`, `komarev.com`, and `img.shields.io` badges verified reachable (`HTTP 200`). (`linkedin.com` returns `HTTP 999` to automated HTTP clients.)
- **Browser Preview Verification**: Rendered locally in headless Chromium across Desktop Dark Mode (`1280px`), Desktop Light Mode (`1280px`), and Mobile (`390px`) with zero broken images.

---

## 4. Deployment Instructions (`SoraPewnaldo/SoraPewnaldo`)

The special profile repository `https://github.com/SoraPewnaldo/SoraPewnaldo` did **not** exist at the time of inspection. Once you are ready to publish:

### Step 1: Create the Profile Repository on GitHub
1. Sign in to GitHub as **`SoraPewnaldo`**.
2. Click **New repository** (`https://github.com/new`).
3. Set **Repository name** to **`SoraPewnaldo`** (must match your username for the special profile README banner to appear).
4. Set visibility to **Public** and leave **Initialize with README** unchecked.
5. Click **Create repository**.

### Step 2: Push Local Project Files
Run the following commands inside `d:\Projects\Github Profile Design\SoraPewnaldo`:

```powershell
cd "d:\Projects\Github Profile Design\SoraPewnaldo"
git init -b main
git add .
git commit -m "feat: launch Grand Line GitHub profile for SoraPewnaldo"
git remote add origin https://github.com/SoraPewnaldo/SoraPewnaldo.git
git push -u origin main
```

### Step 3: Enable & Run the 3D Contribution City Workflow
1. Open `https://github.com/SoraPewnaldo/SoraPewnaldo/settings/actions`.
2. Under **Workflow permissions**, verify **Read and write permissions** is enabled (the workflow also declares `permissions: contents: write`).
3. Go to the **Actions** tab → **GitHub-Profile-3D-Contrib** → click **Run workflow** → **Run workflow**.
4. Once the workflow completes successfully and commits `profile-3d-contrib/profile-night-view.svg`, open `README.md`, uncomment the `profile-night-view.svg` block under **Section E — Navigation Log**, and commit/push:

```html
<div align="center">
  <img src="./profile-3d-contrib/profile-night-view.svg" width="100%" alt="SoraPewnaldo 3D Contribution City" />
</div>
```

*(Optional)* To include private repository contributions in your 3D Contribution City and contribution graph, enable **Include private contributions on my profile** under GitHub **Settings → Public profile → Contributions & Activity**.
