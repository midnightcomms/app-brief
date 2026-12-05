---
category: documentation
title: Architecture and security
---

# Architecture and security

`apps/<category>/*.md` is the reviewed source of truth. YAML front matter holds category, a UTC content-update timestamp, and machine-readable, sourced indicators; prose supplies context and business intelligence. Endpoint profiles require a sourced executable. `presence_mode: web` profiles require a detected exact hostname and generate domain-based network KQL and DNS Sigma without a fabricated browser executable. `scripts/catalog.py generate` derives `generated/<category>/<slug>/*.kql` and `*.yml`. `build` renders escaped Markdown into `_site` and copies detections to downloadable paths. Public page and download URLs retain their flat application-slug paths so existing links continue to work.

The GitHub Pages site contains static HTML, CSS, JavaScript, and detection downloads. Search runs in the browser against local card metadata. There is no backend, account flow, form submission, analytics, remote JavaScript, or runtime data fetch. Markdown raw HTML is disabled. A restrictive CSP meta tag, no-referrer policy, and local assets reduce client-side attack surface. GitHub Pages controls HTTP response headers, so this repository cannot set a response-header CSP or `frame-ancestors`; use a reverse proxy if those headers are required.

The workflow starts with read-only repository permissions. Only the deployment job receives `pages: write` and `id-token: write`. Branch protection should require the validation job, code review, and a restricted Pages environment before publishing. Protect `main` and configure Pages to publish via GitHub Actions.

Profiles must distinguish agent network destinations from consoles and downloads. `detect: false` keeps contextual addresses in the brief without generating weak network rules. Generated Sigma process and DNS rules are informational. Certificate searches inspect observed signatures because vendor certificates rotate.
