---
title: draw.io Diagrams
slug: draw-io-diagrams
category: productivity
summary: Electron desktop diagram editor for flowcharts, technical drawings, and local diagram files.
vendor: draw.io Ltd
website: https://www.diagrams.net/
chart_aliases:
- source_type: windows
  source_id: 9MVVSZK43QQW
  name: draw.io Diagrams
  identity_source: https://apps.microsoft.com/detail/9mvvszk43qqw
  corroboration_source: https://github.com/jgraph/drawio-desktop/issues/972
  scope_note: JGraph maintainer links Store ID 9MVVSZK43QQW to draw.io Desktop. First-party docs name draw.io.exe,
    but current Store package path has not been verified.
- source_type: linux
  source_id: com.jgraph.drawio.desktop
  name: draw.io
  identity_source: https://flathub.org/apps/com.jgraph.drawio.desktop
  corroboration_source: https://github.com/flathub/com.jgraph.drawio.desktop/blob/master/com.jgraph.drawio.desktop.yaml
  scope_note: Exact Flathub com.jgraph.drawio.desktop Linux package. Its image path does not apply to Store, MSI,
    or macOS releases.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Windows
  scope: Microsoft Store draw.io Desktop item 9MVVSZK43QQW; exact Store package folder is not established.
  source: https://github.com/jgraph/drawio-desktop/issues/972
  source_party: first-party
- name: Linux
  scope: Exact Flathub com.jgraph.drawio.desktop package with reviewed Electron image path.
  source: https://flathub.org/apps/com.jgraph.drawio.desktop
  source_party: third-party
- name: macOS
  scope: Upstream native desktop distribution; exact macOS executable path is not reviewed in this card.
  source: https://github.com/jgraph/drawio/wiki/Desktop-App
  source_party: first-party
indicators:
  binaries:
  - value: draw.io.exe
    role: Official draw.io Desktop Windows process; Store-specific package path unverified
    source: https://github.com/jgraph/drawio/wiki/Desktop-App
    source_party: first-party
  paths: []
  domains: []
  certificates: []
recent_research:
- title: ReDoS in the editableCssRules style of SVG images
  url: https://github.com/jgraph/drawio/security/advisories/GHSA-55cm-f4p8-xq88
  published_utc: '2026-10-31'
  scope_note: Core editor advisory; Store desktop applicability depends on embedded version and SVG path.
- title: gpt-url query injection can exfiltrate stored GPT API keys and diagram context
  url: https://github.com/jgraph/drawio/security/advisories/GHSA-v2pv-rjf8-9w9v
  published_utc: '2026-09-16'
  scope_note: Core editor advisory; Store desktop applicability requires feature and version verification.
platform_indicators:
  Linux:
    processes:
    - value: drawio
      role: Native Linux Electron image executed by the exact Flathub run.sh wrapper
      source: https://github.com/flathub/com.jgraph.drawio.desktop/blob/master/com.jgraph.drawio.desktop.yaml
      source_party: third-party
    - value: run.sh
      role: Flatpak launcher script; context only
      source: https://github.com/flathub/com.jgraph.drawio.desktop/blob/master/com.jgraph.drawio.desktop.yaml
      source_party: third-party
      detect: false
    paths:
    - value: /app/main/drawio
      role: Manifest generated wrapper executes this unpacked Electron image
      source: https://github.com/flathub/com.jgraph.drawio.desktop/blob/master/com.jgraph.drawio.desktop.yaml
      source_party: third-party
    - value: /app/bin/run.sh
      role: Manifest installs launcher here; context only
      source: https://github.com/flathub/com.jgraph.drawio.desktop/blob/master/com.jgraph.drawio.desktop.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/com.jgraph.drawio.desktop/
      role: Flatpak per-user data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
---

# draw.io Diagrams

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:jgraph:drawio:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=draw.io). NVD JGraph draw.io family identifies the upstream editor, while Confluence and other add-on CPEs are separate. Desktop applicability depends on the embedded editor version; the CVE list below is restricted to Desktop-named and local file-import findings, with Windows-only scope marked.

## Application brief

[draw.io Desktop](https://github.com/jgraph/drawio-desktop) packages the diagrams.net editor in an Electron app for local diagram editing, export, and offline work. A [project maintainer](https://github.com/jgraph/drawio-desktop/issues/972) confirms the ranked [Microsoft Store item 9MVVSZK43QQW](https://apps.microsoft.com/detail/9mvvszk43qqw). The [Linux Flatpak](https://flathub.org/apps/com.jgraph.drawio.desktop) packages the same desktop editor from the upstream source. The browser editor, Confluence and Jira integrations, Docker image, and downloadable installer are separate deployment modes.

## Operating system support

This card now covers the **Windows** Store item `9MVVSZK43QQW` and the exact **Linux** Flathub package `com.jgraph.drawio.desktop`. [Official desktop documentation](https://github.com/jgraph/drawio/wiki/Desktop-App) also describes a **macOS** native release. Each channel has different packaging and executable paths; this card has a reviewed Linux image selector, while the Windows Store package path and macOS executable path remain unverified.

## Endpoint footprint

The [official desktop wiki](https://github.com/jgraph/drawio/wiki/Desktop-App) names `draw.io.exe` as the Windows binary and documents local command-line export. A [2026 project issue](https://github.com/jgraph/drawio-desktop/issues/2470) explicitly tested both Microsoft Store and portable editions and references `draw.io.exe` in Task Manager. However, no current `WindowsApps` package prefix for Store item `9MVVSZK43QQW` was verified. The [project README](https://github.com/jgraph/drawio-desktop) documents settings under `%APPDATA%\draw.io\`; that is a data path, not a Store executable detector. Require package family and image path before completing the chart OS.

The [exact Linux manifest](https://github.com/flathub/com.jgraph.drawio.desktop/blob/master/com.jgraph.drawio.desktop.yaml) installs `/app/bin/run.sh`, which executes `zypak-wrapper /app/main/drawio`. Its Electron image is `drawio` at `/app/main/drawio`; require that path or the exact Flatpak ref for Linux attribution. The macOS bundle executable path remains a research gap. The Linux package grants home-folder and network access, so local diagram files and user-selected remote integrations may be available.

## Network telemetry

The [desktop wiki](https://github.com/jgraph/drawio/wiki/Desktop-App) describes an offline editor and optional update checks or integrations. Store builds are updated through the Store, while other distributions have different update behavior. No unique destination hostname was verified for the Store or Linux package; browser visits to `app.diagrams.net` are separate evidence.

## Signing certificates

The Store identifies draw.io/JGraph as publisher, but no Store image leaf Authenticode certificate subject, serial, or fingerprint was established. No Linux executable signer leaf was verified for the Flatpak; its manifest establishes source and package identity rather than a signing certificate. Signed installer and portable artifacts do not prove the Store build’s certificate. Verify the installed package and `draw.io.exe` signature.

## Company and iconography

The UK company began as Pimuzar Limited in **2000**, later JGraph Ltd and then draw.io Ltd; [UK company registry records](https://find-and-update.company-information.service.gov.uk/company/04051179) are third-party legal evidence. The [vendor site](https://www.diagrams.net/) shows its current orange crossed-lines diagram icon. The branding also appears in web and plugin products, so it does not identify a specific desktop package.

## Analyst notes

Diagrams may contain credentials, architecture maps, customer data, and hidden metadata. A `draw.io.exe` process does not distinguish Store from portable or MSI. On Linux, `drawio` alone is generic; require `/app/main/drawio` or the exact Flatpak ref. Check file path, package identity, update channel, and version; do not transfer web backend advisories to the Electron package without an affected-code path.

## TPRM intake considerations

**Potential risk.** Users may store sensitive network diagrams and access cloud storage integrations. Imported XML, SVG, and diagram files are untrusted parsing inputs; optional AI or export endpoints may send diagram content or API keys.

**Questions and evidence to request.** Confirm local/offline mode, storage locations, export destinations, connected cloud accounts, plugin controls, AI feature defaults and key handling, diagram retention, update policy by Store or Flathub channel, vulnerability response, signer validation, and data deletion on offboarding.

## CVEs published in the past six months

**Verified NVD product mentions: at least 4.** These CVEs were published from 2026-06-28 through 2026-12-28 UTC and mention this product explicitly; checked 2026-12-28T14:02:43Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-115762](https://nvd.nist.gov/vuln/detail/CVE-2026-115762) | 2026-11-04 | draw.io is a configurable diagramming and whiteboarding application. Prior to 31.1.5, the GraphML decoder contains a prototype-pollution vulnerability. Attacker-controlled GraphML reference keys can address inherited object properties, including prototype objects, and the decoder can then assign attacker-controlled attributes to those objects. Importing… | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-119333](https://nvd.nist.gov/vuln/detail/CVE-2026-119333) | 2026-10-30 | draw.io Desktop is the official Electron build of draw.io. Prior to 31.5.2, the Windows application launched powershell and attrib by bare executable name from src/main/electron.js. When draw.io Desktop was not already running, opening a diagram from File Explorer made the diagram directory the current working directory, allowing a colocated… | 7.8 (v3.1, HIGH) |
| [CVE-2026-114606](https://nvd.nist.gov/vuln/detail/CVE-2026-114606) | 2026-10-22 | draw.io Desktop is the official Electron build of draw.io. Prior to 31.4.4, draw.io Desktop is vulnerable to arbitrary local-file disclosure through the Electron main process's read-side IPC handlers. The readFile, getFileDrafts, getBkpFile, fileStat, isFileWritable, checkFileExists, and watchFile actions operate on a renderer-chosen filesystem path with… | 5.6 (v4.0, MEDIUM) |
| [CVE-2026-58504](https://nvd.nist.gov/vuln/detail/CVE-2026-58504) | 2026-09-21 | draw.io is a configurable diagramming and whiteboarding application. Prior to version 30.2.5, opening or importing a crafted .drawio file can execute attacker-controlled JavaScript in the draw.io origin when selected cells are processed by TextFormatPanel.addFont() in src/main/webapp/js/grapheditor/Format.js. An HTML sibling cell keeps the… | 6.1 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [ReDoS in the editableCssRules style of SVG images](https://github.com/jgraph/drawio/security/advisories/GHSA-55cm-f4p8-xq88) — core editor advisory, 2026-10-31; fixed in 32.6.9. Confirm the Store desktop app embeds an affected editor version and the SVG path before applying it.
- [gpt-url query injection can exfiltrate stored GPT API keys and diagram context](https://github.com/jgraph/drawio/security/advisories/GHSA-v2pv-rjf8-9w9v) — core editor advisory, 2026-09-16; fixed in 31.4.6. Desktop feature exposure and version must be checked.

Neither advisory had a CVE ID in the reviewed publication; they are research leads, not Store-package CVE counts.

## Sources

- [draw.io Desktop official repository](https://github.com/jgraph/drawio-desktop) (First party)
- [Official Desktop App wiki with executable name](https://github.com/jgraph/drawio/wiki/Desktop-App) (First party)
- [Maintainer confirms exact Microsoft Store ID](https://github.com/jgraph/drawio-desktop/issues/972) (First party)
- [Store and portable edition process issue](https://github.com/jgraph/drawio-desktop/issues/2470) (Third party; user report)
- [UK company registration 04051179](https://find-and-update.company-information.service.gov.uk/company/04051179) (Third party)
- [2026 core editor advisory](https://github.com/jgraph/drawio/security/advisories/GHSA-55cm-f4p8-xq88) (First party publication)
- [Exact Linux Flathub listing](https://flathub.org/apps/com.jgraph.drawio.desktop) (Third party; Linux package identity; reviewed 2026-12-28 UTC)
- [Exact Linux manifest](https://github.com/flathub/com.jgraph.drawio.desktop/blob/master/com.jgraph.drawio.desktop.yaml) (Third party; run.sh launcher and `/app/main/drawio` image; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; per-user package data path; reviewed 2026-12-28 UTC)
