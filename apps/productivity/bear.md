---
title: Bear
slug: bear
category: productivity
summary: Apple-platform Markdown note-taking app with local databases, tags, attachments, optional CloudKit sync, and an automation CLI.
vendor: Shiny Frog Ltd.
website: https://bear.app/
chart_aliases:
- source_type: macos
  source_id: '1091189122'
  name: 'Bear: Markdown Notes & Journal'
  identity_source: https://apps.apple.com/ee/app/bear-markdown-notes-journal/id1091189122
  corroboration_source: https://itunes.apple.com/lookup?id=1091189122&country=ee
  scope_note: The Mac App Store marketing title is Bear; the observed app-bundle process and path are for bundle net.shinyfrog.bear and an older release.
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Reviewed Mac App Store ID 1091189122 and bundle net.shinyfrog.bear; observed process/path comes from an older release and must be checked on current 3.x installs.
  source: https://itunes.apple.com/lookup?id=1091189122&country=ee
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Bear
      role: Main macOS application image from a crash report that also names the exact App Store bundle ID; current bundle should be checked locally.
      source: https://community.bear.app/t/bear-no-longer-works-on-big-sur/13914
      source_party: third-party
    - value: bearcli
      role: Optional automation helper inside the Bear app bundle, not necessarily running during normal note use.
      source: https://community.bear.app/t/bear-2-8-bearcli-claude-connector-and-mcp-server/19072
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Bear.app/Contents/MacOS/Bear
      role: Observed main image path of exact net.shinyfrog.bear app; App Store may place or rename the bundle differently.
      source: https://community.bear.app/t/bear-no-longer-works-on-big-sur/13914
      source_party: third-party
    - value: /Applications/Bear.app/Contents/MacOS/bearcli
      role: First-party documented optional command-line helper within the Bear app bundle.
      source: https://community.bear.app/t/bear-2-8-bearcli-claude-connector-and-mcp-server/19072
      source_party: first-party
      detect: false
recent_research: []
---

# Bear

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bear%20markdown%20notes). Exact Shiny Frog Bear note-app CPE search returned no entries on 2026-12-10. Generic Bear matches are not product identity evidence.

## Application brief

[Bear](https://bear.app/) is a Markdown-oriented note editor for Apple users. It stores notes, tags, backlinks, images and file attachments; users can export content and optionally synchronize with CloudKit. The [Mac App Store lookup](https://itunes.apple.com/lookup?id=1091189122&country=ee) identifies **ID 1091189122**, publisher **Shiny Frog Ltd.**, and bundle ID **`net.shinyfrog.bear`** as Mac software. This is the reviewed desktop identity, distinct from the iOS app and Bear Web. A running Bear process establishes local use, not whether a note was synced or shared.

## Operating system support

This chart record covers **macOS**. The [publisher's privacy and sync page](https://bear.app/faq/syncing-privacy/) also discusses iOS and Bear Web, which do not provide a Windows or Linux desktop presence footprint. The Mac app currently listed by Apple is version 3.0.7 at review. Endpoint paths below are sourced from 2.x evidence for the same bundle ID, so the current installed bundle should be checked before excluding presence from a negative hunt.

## Endpoint footprint

A [community crash report](https://community.bear.app/t/bear-no-longer-works-on-big-sur/13914) identifies process **`Bear`**, image **`/Applications/Bear.app/Contents/MacOS/Bear`**, and bundle ID **`net.shinyfrog.bear`** together. The [publisher's Bear 2.8 announcement](https://community.bear.app/t/bear-2-8-bearcli-claude-connector-and-mcp-server/19072) documents optional **`bearcli`** at **`/Applications/Bear.app/Contents/MacOS/bearcli`** for command-line and connector workflows. The CLI is an optional helper, not a substitute for the main process. A [user report](https://community.bear.app/t/cli-bearcli-cant-be-turned-off/19181) shows the app sandbox under `~/Library/Containers/net.shinyfrog.bear/` and a group container beginning `9K33E3U3T4.net.shinyfrog.bear`; these are collection leads, not standalone detection paths. Exact process, bundle ID, image path and installed version should be correlated.

## Network telemetry

Bear's [publisher says](https://bear.app/faq/syncing-privacy/) optional note synchronization uses Apple's CloudKit under the user's iCloud account. A CloudKit connection alone cannot identify Bear, because many Apple applications use it. The publisher says Bear Web uses iCloud login and the app may collect anonymous usage statistics. Attribute network activity to the signed process and review CloudKit account state, sync settings, web sessions and local note changes. No product-exclusive destination was verified for a domain-only presence search.

## Signing certificates

Apple lists **Shiny Frog Ltd.** as the Mac App Store publisher, which is useful business identity but not a measured Apple code-signing leaf subject. No Team ID, certificate fingerprint, or notarization state was sampled from the current 3.x package. Do not generate signer-only searches from the publisher label. Capture `codesign` details and bundle ID from a deployed Mac for a validated signing hunt.

## Company and iconography

The [publisher's 10-year retrospective](https://blog.bear.app/2026/11/bear-turns-10-and-it-still-feels-like-day-one/) dates the project idea to **2013** and its App Store launch to **November 2016**. A [third-party Irish company register profile](https://companycheck.ie/company/609924) lists **Shiny Frog Ltd.** as incorporated in **Ireland on 16 August 2017**; [Italian reporting](https://parma.bologna.repubblica.it/cronaca/2017/08/08/news/da_parma_alla_california_le_note_eleganti_premiate_da_apple-172623607/) places the founding Bear team in Parma, Italy. Those are different company and product origin facts, not an interchangeable founding date. Its recognizable bear-head logo appears on the [Mac App Store listing](https://apps.apple.com/ee/app/bear-markdown-notes-journal/id1091189122), but the bundle ID is stronger identity evidence.

## Analyst notes

Bear notes can contain confidential text, attachments and links. The publisher says notes sync through CloudKit and that note titles and tag names may remain unencrypted for functionality, even when Advanced Data Protection is enabled. Bear 2.8 added a command-line helper and a connector/MCP workflow, increasing potential automation paths; assess access controls and connector configuration on deployed systems. A 2.x crash report demonstrates an exact process and path, but the current 3.x build has not been sampled locally.

## TPRM intake considerations

**Potential risk.** Employees may store sensitive business information in notes and sync it through a personal or managed Apple ID. The group container and CLI/connector increase the ways local data can be accessed or exported. CloudKit controls and Advanced Data Protection settings affect data handling, and the vendor cannot be assumed to have visibility into every synced note.

**Questions and evidence to request.** Document approved note data classes, managed Apple ID use, CloudKit region and retention, sync/backup and recovery, ADP and note-encryption policy, CLI and connector access, web-session policy, export and offboarding plan, device management controls, security contact, and support/legal contracting entity. Verify the installed Mac version, bundle ID and signature before allowing a signer-based detection.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T14:06:35Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware campaign or security advisory specifically naming the official **Bear notes app** was verified. The [publisher's November 2026 product retrospective](https://blog.bear.app/2026/11/bear-turns-10-and-it-still-feels-like-day-one/) describes privacy architecture, but is product documentation rather than an incident report. The [May 2026 CLI privacy discussion](https://community.bear.app/t/cli-bearcli-cant-be-turned-off/19181) predates the six-month window and remains a TPRM review lead, not a recent threat-intelligence finding.

## Sources

- [Mac App Store exact desktop identity](https://itunes.apple.com/lookup?id=1091189122&country=ee) (Third party)
- [Bear product and icon](https://bear.app/) (First party)
- [Publisher CloudKit and privacy description](https://bear.app/faq/syncing-privacy/) (First party)
- [Publisher Bear history](https://blog.bear.app/2026/11/bear-turns-10-and-it-still-feels-like-day-one/) (First party)
- [Publisher BearCLI announcement](https://community.bear.app/t/bear-2-8-bearcli-claude-connector-and-mcp-server/19072) (First party)
- [Exact bundle, main process and image path crash report](https://community.bear.app/t/bear-no-longer-works-on-big-sur/13914) (Third party)
- [Sandbox and group-container observation](https://community.bear.app/t/cli-bearcli-cant-be-turned-off/19181) (Third party)
- [Irish legal-entity record](https://companycheck.ie/company/609924) (Third party)
- [Italian account of founding team](https://parma.bologna.repubblica.it/cronaca/2017/08/08/news/da_parma_alla_california_le_note_eleganti_premiate_da_apple-172623607/) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bear%20markdown%20notes) (Third party)
