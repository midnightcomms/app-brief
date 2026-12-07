---
title: DesktopNow
slug: desktopnow
summary: Windows remote desktop and file-access server reached through a browser.
vendor: NCH Software
website: https://www.nchsoftware.com/remotedesktop/index.html
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:42:51Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DesktopNow
  scope_note: An exact product CPE mapping was not established during this review. The public API was rate limited;
    this is not a claim that no CPE or CVEs exist.
cve_snapshot:
  checked_utc: '2026-12-07T13:42:51Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: Windows host installation; remote users connect from a browser on other platforms.
  source: https://www.nchsoftware.com/remotedesktop/index.html
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: desktopnow.exe
    role: LOLRMM-reported Windows DesktopNow executable.
    source: https://lolrmm.io/tools/desktopnow/
    source_party: third-party
  paths: []
  domains:
  - value: nchuser.com
    role: LOLRMM tenant hostname lead; not confirmed as agent-only traffic.
    source: https://lolrmm.io/tools/desktopnow/
    source_party: third-party
    detect: false
  certificates: []
---

# DesktopNow

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DesktopNow). An exact product CPE mapping was not established during this review. The public API was rate limited; this is not a claim that no CPE or CVEs exist.

## Application brief

DesktopNow exposes a Windows desktop, selected folders and file upload/download to a remote browser session. The publisher states that browser access may come from mobile or another computer, while the host software’s listed requirements are Windows 7 through Windows 11. The host is therefore the presence target; a browser visit from macOS or Linux does not mean DesktopNow is installed there.

## Endpoint footprint

**Windows processes and executables**

- `desktopnow.exe` — LOLRMM-reported Windows DesktopNow executable. ([third party](https://lolrmm.io/tools/desktopnow/)).

LOLRMM records `desktopnow.exe`, but the reviewed vendor page does not publish a stable installation directory. Hunt the process with NCH product metadata, installer/service registration and remote-access configuration; do not infer the default path from other NCH utilities.

## Operating system support

- **Windows:** Windows host installation; remote users connect from a browser on other platforms. ([first party](https://www.nchsoftware.com/remotedesktop/index.html)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

The product supports remote browser access and SSL-protected sessions. LOLRMM lists the `*.nchuser.com` family, likely account- or host-specific; treat it as context only until a local connection maps it to `desktopnow.exe`. Browser activity to an NCH-hosted page is insufficient for endpoint presence.

**Reviewed hostname leads**

- `nchuser.com` — LOLRMM tenant hostname lead; not confirmed as agent-only traffic. ([third party](https://lolrmm.io/tools/desktopnow/)); context only.

## Signing certificates

No current DesktopNow signer subject or leaf certificate was established in the reviewed sources. Inspect the local PE signature, NCH product metadata and installer hash before treating a signer as a detection key.

## Company and iconography

NCH Software publishes a large utility portfolio and the DesktopNow page uses its blue-and-orange NCH brand. The exact incorporation year and country of the contracting publisher entity were not established in this review.

## Analyst notes

A DesktopNow endpoint can expose both interactive desktop control and files. Review configured folders, local users, SSL settings, account registration, inbound or relay sessions and file-transfer records. Confirm whether the process is a persistent host before attributing remote access.

## TPRM intake considerations

Ask which folders and applications become remotely accessible, how passwords and identities are managed, whether MFA is supported, and how external access is revoked. Request details on SSL configuration, relay/data storage, logging and file-transfer retention, software updates and removal of unattended access after offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:42:51Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/desktopnow/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [DesktopNow features and Windows requirements](https://www.nchsoftware.com/remotedesktop/index.html) (first party)
