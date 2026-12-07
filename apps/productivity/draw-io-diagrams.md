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
updated: '2026-12-07'
updated_utc: '2026-12-07T03:45:50Z'
supported_os:
- name: Windows
  scope: Microsoft Store draw.io Desktop item 9MVVSZK43QQW; exact Store package folder is not established.
  source: https://github.com/jgraph/drawio-desktop/issues/972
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
---

# draw.io Diagrams

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=draw.io%20Desktop%20Microsoft%20Store). No exact NVD CPE was verified for draw.io Desktop Store item 9MVVSZK43QQW; browser, Atlassian, server, and Electron component issues require separate scope checks.

## Application brief

[draw.io Desktop](https://github.com/jgraph/drawio-desktop) packages the diagrams.net editor in an Electron app for local diagram editing, export, and offline work. A [project maintainer](https://github.com/jgraph/drawio-desktop/issues/972) confirms the ranked [Microsoft Store item 9MVVSZK43QQW](https://apps.microsoft.com/detail/9mvvszk43qqw). The browser editor, Confluence and Jira integrations, Docker image, and downloadable installer are different deployment modes.

## Operating system support

The ranked package is **Windows** Store desktop. [Official desktop documentation](https://github.com/jgraph/drawio/wiki/Desktop-App) also describes Mac and Linux binaries, but this card’s reviewed chart link and Windows executable apply only to the Store item.

## Endpoint footprint

The [official desktop wiki](https://github.com/jgraph/drawio/wiki/Desktop-App) names `draw.io.exe` as the Windows binary and documents local command-line export. A [2026 project issue](https://github.com/jgraph/drawio-desktop/issues/2470) explicitly tested both Microsoft Store and portable editions and references `draw.io.exe` in Task Manager. However, no current `WindowsApps` package prefix for Store item `9MVVSZK43QQW` was verified. The [project README](https://github.com/jgraph/drawio-desktop) documents settings under `%APPDATA%\draw.io\`; that is a data path, not a Store executable detector. Require package family and image path before completing the chart OS.

## Network telemetry

The [desktop wiki](https://github.com/jgraph/drawio/wiki/Desktop-App) describes an offline editor and optional update checks or integrations. Store builds are updated through the Store, while other distributions have different update behavior. No unique destination hostname was verified for this Store package; browser visits to `app.diagrams.net` are separate evidence.

## Signing certificates

The Store identifies draw.io/JGraph as publisher, but no Store image leaf Authenticode certificate subject, serial, or fingerprint was established. Signed installer and portable artifacts do not prove the Store build’s certificate. Verify the installed package and `draw.io.exe` signature.

## Company and iconography

The UK company began as Pimuzar Limited in **2000**, later JGraph Ltd and then draw.io Ltd; [UK company registry records](https://find-and-update.company-information.service.gov.uk/company/04051179) are third-party legal evidence. The [vendor site](https://www.diagrams.net/) shows its current orange crossed-lines diagram icon. The branding also appears in web and plugin products, so it does not identify a specific desktop package.

## Analyst notes

Diagrams may contain credentials, architecture maps, customer data, and hidden metadata. A `draw.io.exe` process does not distinguish Store from portable or MSI. Check file path, package identity, update channel, and version; do not transfer web backend advisories to the Electron package without an affected-code path.

## TPRM intake considerations

**Potential risk.** Users may store sensitive network diagrams and access cloud storage integrations. Imported XML, SVG, and diagram files are untrusted parsing inputs; optional AI or export endpoints may send diagram content or API keys.

**Questions and evidence to request.** Confirm local/offline mode, storage locations, export destinations, connected cloud accounts, plugin controls, AI feature defaults and key handling, diagram retention, update policy by Store channel, vulnerability response, signer validation, and data deletion on offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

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
