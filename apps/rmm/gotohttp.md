---
title: GotoHTTP
slug: gotohttp
summary: Portable cross-platform remote-control host with browser-based controller access.
vendor: GotoHTTP
website: https://gotohttp.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:39:45Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GotoHTTP
  scope_note: An exact product CPE mapping was not established during this review. The public API was rate limited;
    this is not a claim that no CPE or CVEs exist.
cve_snapshot:
  checked_utc: '2026-12-07T13:39:45Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: Portable host executable; can run at boot for unattended access.
  source: https://gotohttp.com/goto/help/win.12x
  source_party: first-party
- name: macOS
  scope: Native DMG-installed remote host; exact process basename is unverified.
  source: https://gotohttp.com/goto/help/mac.12x
  source_party: first-party
- name: Linux
  scope: Portable GUI or CLI remote host in extracted tarball.
  source: https://pay.gotohttp.com/goto/help/linux.12x
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: GotoHTTP.exe
    role: Portable 32-bit Windows remote host image.
    source: https://gotohttp.com/goto/help/win.12x
    source_party: first-party
  - value: GotoHTTP_x64.exe
    role: Portable 64-bit Windows remote host image.
    source: https://gotohttp.com/goto/help/win.12x
    source_party: first-party
  paths: []
  domains:
  - value: gotohttp.com
    role: Publisher/download website; not a fixed host-only session endpoint.
    source: https://lolrmm.io/tools/gotohttp/
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gotohttp
      role: Vendor-documented Linux GUI host executable.
      source: https://pay.gotohttp.com/goto/help/linux.12x
      source_party: first-party
    - value: gotohttp_cli
      role: Vendor-documented Linux command-line host executable.
      source: https://pay.gotohttp.com/goto/help/linux.12x
      source_party: first-party
    paths: []
  macOS:
    processes: []
    paths: []
---

# GotoHTTP

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GotoHTTP). An exact product CPE mapping was not established during this review. The public API was rate limited; this is not a claim that no CPE or CVEs exist.

## Application brief

GotoHTTP runs on the computer being controlled while a remote operator can use an HTML5 browser as the controller. The Windows and Linux packages are portable; Windows provides separate 32-bit and x64 executables, and Linux ships GUI and CLI host images. The macOS DMG installs a native host but its exact current process basename was not verified. Unattended startup is an optional persistent mode.

## Endpoint footprint

**Windows processes and executables**

- `GotoHTTP.exe` — Portable 32-bit Windows remote host image. ([first party](https://gotohttp.com/goto/help/win.12x)).
- `GotoHTTP_x64.exe` — Portable 64-bit Windows remote host image. ([first party](https://gotohttp.com/goto/help/win.12x)).

**Linux process names**

- `gotohttp` — Vendor-documented Linux GUI host executable. ([first party](https://pay.gotohttp.com/goto/help/linux.12x)).
- `gotohttp_cli` — Vendor-documented Linux command-line host executable. ([first party](https://pay.gotohttp.com/goto/help/linux.12x)).

The macOS edition is supported, but the reviewed material does not establish its runtime process name or installed executable path; no Mac process rule is generated.

Portable Windows and Linux editions can be extracted to arbitrary directories, so no fixed path guard is asserted. The Linux GUI/CLI names are vendor documented; they are not aliases for a browser client. The host stores `gotohttp.ini` beside the executable, and moving the file can reset its access code.

## Operating system support

- **Windows:** Portable host executable; can run at boot for unattended access. ([first party](https://gotohttp.com/goto/help/win.12x)).
- **macOS:** Native DMG-installed remote host; exact process basename is unverified. ([first party](https://gotohttp.com/goto/help/mac.12x)).
- **Linux:** Portable GUI or CLI remote host in extracted tarball. ([first party](https://pay.gotohttp.com/goto/help/linux.12x)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

The computer ID and access code mediate sessions, with product infrastructure depending on deployment. LOLRMM’s bare domain is not agent-only telemetry. Review outbound connections from the exact host image and approved IDs, and avoid treating a browser visit to the website as installed remote-control software.

**Reviewed hostname leads**

- `gotohttp.com` — Publisher/download website; not a fixed host-only session endpoint. ([third party](https://lolrmm.io/tools/gotohttp/)); context only.

## Signing certificates

LOLRMM reports a sampled Windows signer, **合肥屏播网络科技有限公司**. The reviewed source does not establish a reusable full leaf certificate chain, SHA-256 fingerprint or expiry across releases. Validate the observed portable executable’s signature and download provenance.

## Company and iconography

GotoHTTP’s site provides its wordmark, platform icons and product download identity. The sampled Chinese-language signer points to a company name, but a reliable founding year, country of incorporation and legal relationship to the site were not established in this review.

## Analyst notes

The host can persist at boot or run temporarily, and the controller may leave no native process on its own endpoint. Check process creation, service/autostart registration, adjacent `gotohttp.ini`, access-code changes, file-transfer settings and remote session timing. A portable copy outside Program Files is expected for this product but still needs authorization.

## TPRM intake considerations

Ask how operator IDs and access codes are issued, rotated and revoked, whether MFA and allowlists are available, and which settings permit unattended access, file transfer and multiple controllers. Request relay architecture, encryption details, session/audit retention, update signature validation, host removal and regional data handling.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:39:45Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/gotohttp/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [GotoHTTP Windows portable installation](https://gotohttp.com/goto/help/win.12x) (first party)
- [GotoHTTP Linux GUI and CLI installation](https://pay.gotohttp.com/goto/help/linux.12x) (first party)
- [GotoHTTP macOS installation](https://gotohttp.com/goto/help/mac.12x) (first party)
- [GotoHTTP access-code configuration](https://gotohttp.com/goto/help/faq.12x) (first party)
