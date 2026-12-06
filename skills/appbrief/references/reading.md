---
category: documentation
title: Reading AppBrief
---

# Reading AppBrief

The published [catalog.json](https://midnightcomms.github.io/app-brief/catalog.json) has `schema_version: 3`. A local site build writes the same artifact to `_site/catalog.json`. Check `generated_utc` before using it as a current snapshot. The site is static and read-only; its search, category, status, OS, region, threat-research, sort, and pagination controls run locally in the browser.

Use the bundled read-only helper for record discovery. Prefer the local build when working in the repository. Without `--catalog`, the helper fetches only the pinned HTTPS catalog URL by GET, without redirects; if shell network access is unavailable, use the local build or a read-only web tool:

```bash
python3 scripts/catalog_cli.py --catalog /path/to/AppBrief/_site/catalog.json search 'AnyDesk' --limit 10
python3 scripts/catalog_cli.py --catalog /path/to/AppBrief/_site/catalog.json search 'AnyDesk' --type brief
python3 scripts/catalog_cli.py --catalog /path/to/AppBrief/_site/catalog.json show anydesk --category remote-access
```

Run these commands from the skill folder, or use an absolute path to the helper. Output is JSON. Search results are **source records**, not the number of homepage cards. `show` returns one reviewed brief with its full profile, Markdown, and resolved detection links.

## Data contract

- `applications` contains reviewed profiles. Select a profile with its `category` and `slug`; its `status` is `completed`. `profile` contains supported OS scope, indicators, research links, CPE/CVE snapshot, signing review, and `updated_utc`. `publisher` contains sourced founding/origin facts. `brief_markdown` is display content. `source_markdown` points to the repository source.
- `ranked_applications` contains distinct source chart records, including store identity, source type, rank, supported OS, and status. `completed` means its exact product/package and chart OS are linked to reviewed endpoint evidence through `research_brief`. `related_brief` is an identity link only; that chart remains `in-progress`. A rank is not evidence of an endpoint installation.
- `brief_groups` and `product_groups` describe reviewed one-card product-family and cross-store chart relationships. `identity_only_links` preserve uncompleted chart research. Similar titles alone do not establish product identity. Do not count raw records as homepage cards.
- `ranking_sources` separates popularity signals; compare rank only within the same source and geography. KQL, Sigma, and LogScale template counts are not application counts.

The site's `page` and `detections` entries are relative to `https://midnightcomms.github.io/app-brief/`. Resolve against that root. Individual templates are browser-rendered on profile pages and downloadable at their original paths; catalog-wide ZIP downloads are on the home page. A `detect: false` indicator is context only. A process with `require_marker: true` also requires its `command_line_marker`; do not search its name or context-only path alone as a product-specific hunt.

Report OS support separately from verified OS-specific process and path coverage. A supported Mac or Linux app may have an explicit research gap. Web-only host queries establish destination contact, not a native client or authenticated session. Signer-name hunts need file and product corroboration because a signer can cover many products and certificates rotate. Preserve first-party/third-party labels and distinguish vendor claims from independent observations. The recent-research and CVE sections are dated snapshots, not exhaustive current threat intelligence.
