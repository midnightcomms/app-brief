---
title: AeroAdmin
slug: aeroadmin
summary: Portable Windows remote desktop client with optional service-mode unattended access.
vendor: AeroAdmin LLC
website: https://www.aeroadmin.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:46:30Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AeroAdmin
  scope_note: An exact product CPE mapping was not established during this review. The public API was rate limited;
    this is not a claim that no CPE or CVEs exist.
cve_snapshot:
  checked_utc: '2026-12-07T13:46:30Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: Portable attended client and optional startup service for unattended access.
  source: https://www.aeroadmin.com/en/downloads.html
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: AeroAdmin.exe
    role: Vendor-published portable Windows remote-control image.
    source: https://www.aeroadmin.com/en/downloads.html
    source_party: first-party
  paths: []
  domains:
  - value: aeroadmin.com
    role: Publisher/download domain; not an endpoint-only session host.
    source: https://lolrmm.io/tools/aeroadmin/
    source_party: third-party
    detect: false
  - value: auth10.aeroadmin.com
    role: Example authentication host within LOLRMM `auth*` family; validate against local traffic.
    source: https://lolrmm.io/tools/aeroadmin/
    source_party: third-party
    detect: false
  certificates: []
---

# AeroAdmin

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AeroAdmin). An exact product CPE mapping was not established during this review. The public API was rate limited; this is not a claim that no CPE or CVEs exist.

## Application brief

AeroAdmin runs on both the operator and remote Windows computer without a normal installation. It uses a remote AeroAdmin ID and access-rights settings for desktop control and file transfer; the remote computer can optionally install an AeroAdmin Windows service and auto-start before user logon. Corporate builds may customize logo, icon and access settings, so visual identity can differ from the public download.

## Endpoint footprint

**Windows processes and executables**

- `AeroAdmin.exe` — Vendor-published portable Windows remote-control image. ([first party](https://www.aeroadmin.com/en/downloads.html)).

The current vendor download page identifies `AeroAdmin.exe`. A portable copy can execute from any writable directory, so no default folder guard is asserted. Service-mode persistence should be confirmed through Windows service configuration; a lone process does not prove the computer was accepting unattended access.

## Operating system support

- **Windows:** Portable attended client and optional startup service for unattended access. ([first party](https://www.aeroadmin.com/en/downloads.html)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

AeroAdmin can use regional repeaters, direct IP connections or a private router configured by the organization. LOLRMM records an `auth*.aeroadmin.com` host family, but a single host or bare publisher domain is insufficient to prove endpoint presence. Tie outbound connections to `AeroAdmin.exe`, the configured access mode and a remote session.

**Reviewed hostname leads**

- `aeroadmin.com` — Publisher/download domain; not an endpoint-only session host. ([third party](https://lolrmm.io/tools/aeroadmin/)); context only.
- `auth10.aeroadmin.com` — Example authentication host within LOLRMM `auth*` family; validate against local traffic. ([third party](https://lolrmm.io/tools/aeroadmin/)); context only.

## Signing certificates

LOLRMM reports **Aeroadmin LLC** on a sampled Windows executable with certificate thumbprint `3D359801E29FCAFAF08983A0FDEA20798CC451A3`. This is one sample and does not establish the current leaf SHA-256 certificate, expiry or every branded build. Validate the observed file signature locally.

## Company and iconography

The AeroAdmin website displays the product’s blue remote-screen branding and offers custom corporate logos/icons. LOLRMM attributes a sampled signature to AeroAdmin LLC. A reliable founding year and country for that exact legal entity were not established.

## Analyst notes

Check whether AeroAdmin was operator-side, an attended host or an unattended service. Review access-rights allowlists, `ANY` operator setting, static passwords, privilege elevation, service installation, file-transfer logs and contact book. Portable execution is normal for this tool; unauthorized use requires organizational context.

## TPRM intake considerations

Ask whether a corporate-branded build is distributed and how its signer is validated. Review operator identity and MFA, static password lifecycle, access-rights default, unattended service inventory, session logging, file transfer, private router or repeater locations, encryption, update channel and revocation during offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:46:30Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/aeroadmin/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [AeroAdmin current Windows download and customization](https://www.aeroadmin.com/en/downloads.html) (first party)
- [AeroAdmin unattended service setup](https://www.aeroadmin.com/en/unattended_access.html) (first party)
