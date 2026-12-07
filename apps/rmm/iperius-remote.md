---
title: Iperius Remote
slug: iperius-remote
summary: Portable and service-capable remote support client for attended and unattended access.
vendor: Enter S.r.l.
website: https://www.iperiusremote.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:39:45Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Iperius%20Remote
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
  scope: Portable IperiusRemote.exe or installed service for unattended access.
  source: https://www.iperiusremote.com/18152/how-to-uninstall-iperius-remote
  source_party: first-party
- name: macOS
  scope: Native Iperius Remote app, with a separate installation/removal workflow.
  source: https://www.iperiusremote.com/18152/how-to-uninstall-iperius-remote
  source_party: first-party
- name: Linux
  scope: Vendor feature page lists Linux remote support; exact resident binary remains unverified.
  source: https://www.iperiusremote.com/iperius-remote-support-software-features.aspx
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: IperiusRemote.exe
    role: Main Windows remote-support image; portable and installed modes.
    source: https://www.iperiusremote.com/18152/how-to-uninstall-iperius-remote
    source_party: first-party
  paths: []
  domains:
  - value: iperiusremote.com
    role: Publisher site and one LOLRMM hostname lead; not a fixed agent-only relay.
    source: https://lolrmm.io/tools/iperius-remote/
    source_party: third-party
    detect: false
  certificates: []
---

# Iperius Remote

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Iperius%20Remote). An exact product CPE mapping was not established during this review. The public API was rate limited; this is not a claim that no CPE or CVEs exist.

## Application brief

Iperius Remote supports attended help-desk sessions, file transfer and unattended endpoint access. On Windows, the vendor allows the same `IperiusRemote.exe` to run as a portable process or to be installed as a service that reconnects after reboot. The macOS client is separately packaged and the vendor advertises Linux support; this review does not project the Windows image name onto either platform.

## Endpoint footprint

**Windows processes and executables**

- `IperiusRemote.exe` — Main Windows remote-support image; portable and installed modes. ([first party](https://www.iperiusremote.com/18152/how-to-uninstall-iperius-remote)).

Portable mode intentionally has no stable installation directory, so the Windows rule keys on the vendor-documented image name without a path guard. Service mode should also produce a service registration and automatic restart behavior. A Mac app bundle or Linux package may require separate process evidence before an OS-specific hunt is trusted.

## Operating system support

- **Windows:** Portable IperiusRemote.exe or installed service for unattended access. ([first party](https://www.iperiusremote.com/18152/how-to-uninstall-iperius-remote)).
- **macOS:** Native Iperius Remote app, with a separate installation/removal workflow. ([first party](https://www.iperiusremote.com/18152/how-to-uninstall-iperius-remote)).
- **Linux:** Vendor feature page lists Linux remote support; exact resident binary remains unverified. ([first party](https://www.iperiusremote.com/iperius-remote-support-software-features.aspx)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

The product establishes remote-support sessions through vendor-managed infrastructure but the exact tenant and relay host can vary. The publisher website in LOLRMM is context only. Correlate the Iperius process with outbound TLS, a session start and the registered support account before attributing an endpoint to approved or unapproved access.

**Reviewed hostname leads**

- `iperiusremote.com` — Publisher site and one LOLRMM hostname lead; not a fixed agent-only relay. ([third party](https://lolrmm.io/tools/iperius-remote/)); context only.

## Signing certificates

LOLRMM reports **ENTER S.R.L.** as a signer on a sampled Iperius Remote file. This sample-scoped identity is not a complete current certificate inventory. Query the local executable signature, chain, timestamp and version; portable copies may have different provenance.

## Company and iconography

Enter S.r.l. publishes Iperius Remote and its orange-and-blue remote-support identity. The official Iperius pages carry the current logo and download branding. A reliable incorporation year and country for the exact publisher entity were not established in this review.

## Analyst notes

A single process hit can reflect a one-off customer support session or a persistent unattended installation. Check service creation, fixed access password setup, account association, file transfer and session recordings. A portable executable in Downloads is higher context risk than a managed software-deployment path, but neither is inherently malicious.

## TPRM intake considerations

Determine whether persistent access is enabled, who sets the unattended password, whether MFA and per-device roles are enforced, and whether users can revoke access. Request details on relay encryption, session logging and recordings, file-transfer restrictions, subprocess execution, data residency, software update trust and offboarding that disables service mode and deletes enrolled devices.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:39:45Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/iperius-remote/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Iperius Windows and macOS removal guidance](https://www.iperiusremote.com/18152/how-to-uninstall-iperius-remote) (first party)
- [Iperius unattended Windows service setup](https://www.iperiusremote.com/18138/install-iperius-remote-as-service-for-unattended-automatic-access/) (first party)
- [Iperius product platform features](https://www.iperiusremote.com/iperius-remote-support-software-features.aspx) (first party)
