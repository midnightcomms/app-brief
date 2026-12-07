---
title: Royal TS / Royal TSX
slug: royal-ts
vendor: Royal Apps GmbH
website: https://www.royalapps.com/
summary: Windows and macOS connection manager for RDP, SSH, VNC and related remote protocols.
category: rmm
supported_os:
- name: Windows
  scope: Royal TS desktop client; separate Royal Server product not included.
  source: https://www.royalapps.com/ts/win/download
  source_party: first-party
- name: macOS
  scope: Royal TSX desktop client, including vendor drag-to-Applications install.
  source: https://community.royalapps.com/t/install-and-uninstall-instructions/222
  source_party: first-party
indicators:
  binaries:
  - value: royalts.exe
    role: Royal TS Windows connection manager
    source: https://lolrmm.io/tools/royal-ts/
    source_party: third-party
  paths: []
  domains:
  - value: royalapps.com
    role: Licensing/download/website, not connection destination
    source: https://lolrmm.io/tools/royal-ts/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Royal%20TS%20/%20Royal%20TSX
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:44:31Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:49:56Z'
platform_indicators:
  macOS:
    processes:
    - value: Royal TSX
      role: Application name; runtime executable to verify
      source: https://www.royalapps.com/ts/win/download
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Royal TSX.app
      role: Vendor-documented Mac Applications installation target
      source: https://community.royalapps.com/t/install-and-uninstall-instructions/222
      source_party: first-party
---

# Royal TS / Royal TSX

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Royal%20TS%20/%20Royal%20TSX). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

Royal TS and Royal TSX are the Windows and Mac desktop clients for managing remote connections, credentials and documents. They can launch RDP, SSH, VNC and other protocols. Royal Server is a separately installed server/gateway; it is not bundled into this client’s endpoint indicators.

## Endpoint footprint

LOLRMM records `royalts.exe` on Windows. The vendor download page distinguishes Royal TS for Windows from Royal TSX for macOS, and installation guidance puts Royal TSX in `/Applications`. No stable Windows absolute path was established. The Mac application bundle is strong install evidence, but its runtime process name requires local confirmation.

## Operating system support

- **Windows:** Royal TS desktop client; separate Royal Server product not included. ([source](https://www.royalapps.com/ts/win/download), First party).
- **macOS:** Royal TSX desktop client, including vendor drag-to-Applications install. ([source](https://community.royalapps.com/t/install-and-uninstall-instructions/222), First party).

## Network telemetry

Targets are administrator-defined servers and gateways, so no universal RDP/SSH/VNC destination exists. `royalapps.com` may appear for downloads or licensing and is context only. Inspect saved connection documents and process-bound destinations under authorized scope.

## Signing certificates

LOLRMM observed a Royal Apps GmbH signer on a Windows Royal TS sample. Verify the current Windows certificate and macOS Developer ID on installed releases.

## Company and iconography

Royal Apps GmbH identifies its legal office in Vienna, Austria. The official Royal Apps site uses a crown symbol and separates Royal TS, Royal TSX and Royal Server marks. The incorporation year was not established from reviewed source material.

## Analyst notes

Royal TS is a connection manager, not a resident remote host by default. A local executable hit indicates administrator tooling; identify connection targets, credential storage and Royal Server use before treating it as an exposed endpoint.

## TPRM intake considerations

Request credential-vault and document encryption controls, MFA/gateway options, connection audit, shared-document governance, plugin trust, update signing, certificate pinning and license/account offboarding. Include Royal Server separately if the organization deploys that gateway.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:44:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.royalapps.com/) (First party)
- [Product or indicator evidence](https://docs.royalapps.com/r2023/royalts/introduction/what-is-royal-ts.html) (First party)
- [Product or indicator evidence](https://community.royalapps.com/t/general-license-terms-eula/212) (First party)
- [Product or indicator evidence](https://www.royalapps.com/ts/win/download) (First party)
- [Product or indicator evidence](https://community.royalapps.com/t/install-and-uninstall-instructions/222) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/royal-ts/) (Third party)
- [LOLRMM Royal TS / Royal TSX record](https://lolrmm.io/tools/royal-ts/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
