---
title: ezHelp
slug: ezhelp
vendor: MidasSoft Co., Ltd.
website: https://www.ezhelp.co.kr/
summary: Korean attended remote-support product with customer client and operator manager/viewer.
category: rmm
supported_os:
- name: Windows
  scope: Windows customer remote-support client and operator manager/viewer.
  source: https://www.ezhelp.co.kr/www/customer/faq
  source_party: first-party
indicators:
  binaries:
  - value: ezhelpclient.exe
    role: Windows customer-side support client attachment named in official FAQ.
    source: https://www.ezhelp.co.kr/www/customer/faq
    source_party: first-party
  - value: ezHelpManager.exe
    role: Operator manager process; FAQ names the program but not its .exe extension.
    source: https://lolrmm.io/tools/ezhelp/
    source_party: third-party
    detect: false
  - value: ezhelpclientmanager.exe
    role: Historical Windows client manager sample; edition and persistence unverified.
    source: https://lolrmm.io/tools/ezhelp/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\ezhelp\server\
    role: Historical third-party client-manager install directory; not a current default.
    source: https://www.joesandbox.com/analysis/1512273
    source_party: third-party
    detect: false
  domains:
  - value: ezhelp.co.kr
    role: Official website and client-download context, not a verified session destination.
    source: https://www.ezhelp.co.kr/www/customer/faq
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ezHelp%20MidasSoft
  scope_note: No exact ezHelp customer-client CPE mapping was confirmed; an NVD API rate limit prevents
    treating this as evidence of absence.
cve_snapshot:
  checked_utc: '2026-12-07T16:57:29Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T16:57:29Z'
---

# ezHelp

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ezHelp%20MidasSoft). No exact ezHelp customer-client CPE mapping was confirmed; an NVD API rate limit prevents treating this as evidence of absence.

## Application brief

ezHelp provides an attended remote-support workflow between a customer Windows client and a support operator’s manager/viewer. The official FAQ separately identifies a customer-client download and operator applications, so these roles must be kept distinct in detection and intake. The FAQ also discusses Windows firewall exceptions for the operator components.

## Endpoint footprint

The publisher FAQ links an `ezhelpclient.exe` customer attachment. LOLRMM lists `ezHelpManager.exe` and `ezhelpclientmanager.exe`, but those names are historical or operator-scoped and remain context only. A sandboxed third-party sample gives `C:\Program Files (x86)\ezhelp\server\` for a client manager; its version cannot establish a present-day default. macOS and Linux native clients were not verified.

## Operating system support

- **Windows:** Windows customer remote-support client and operator manager/viewer. ([first-party](https://www.ezhelp.co.kr/www/customer/faq)).

## Network telemetry

The official site is a download and support portal, not necessarily the relay used by each session. Session endpoints can depend on tenant deployment; no stable product-specific relay domain was verified. Use the client process, destination, operator invitation and time correlation.

## Signing certificates

No current Authenticode signer or certificate chain for the official customer client was verified. Verify the locally obtained `ezhelpclient.exe` before using signer-based controls.

## Company and iconography

The product is published by South Korean MidasSoft; its Korean-language site and Google Play publisher record use ezHelp branding. The exact corporate founding year was not verified. The visible product identity is the ezHelp wordmark; do not rely on icon color alone because customer builds can vary.

## Analyst notes

The customer client and operator manager/viewer are not interchangeable evidence. A historical sandbox path can guide triage but is excluded from generated detections. Confirm whether a session was initiated by a documented support ticket.

## TPRM intake considerations

Request consent and invitation workflow, technician identity/MFA, session code lifetime, remote elevation, file transfer, clipboard policy, session recording, retention, hosting and data residency, customer-branded build handling, patch support and incident notification. Distinguish on-demand customer clients from any persistent service edition.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T16:57:29Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security story published in the six-month window was verified during this review.

## Sources and credits

- [Official ezHelp FAQ](https://www.ezhelp.co.kr/www/customer/faq) (first-party)
- [Historical Joe Sandbox analysis](https://www.joesandbox.com/analysis/1512273) (third-party)
- [LOLRMM ezHelp record](https://lolrmm.io/tools/ezhelp/) (third-party)
- [MidasSoft Play publisher listing](https://play.google.com/store/apps/details?id=com.midassoft.ezhelp) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
