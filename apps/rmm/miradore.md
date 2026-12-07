---
title: Miradore Online Client
slug: miradore
category: rmm
summary: Device-management client for inventory, software deployment, scripts, and remote endpoint operations.
vendor: Miradore
website: https://www.miradore.com/
supported_os:
- name: Windows
  scope: Miradore Online Client required for advanced Windows package and script deployment; MDM-only devices differ.
  source: https://www.miradore.com/knowledge/windows/how-to-deploy-apps-and-scripts-to-windows-devices/
  source_party: first-party
indicators:
  binaries:
  - value: MiradoreClient.exe
    role: Windows Online Client executable observed in independent sandbox analysis.
    source: https://tria.ge/251015-alx6gswry6/behavioral1
    source_party: third-party
  paths:
  - value: C:\Program Files\Miradore\OnlineClient\bin\MiradoreClient.exe
    role: Observed client image in independent sandbox execution.
    source: https://tria.ge/251015-alx6gswry6/behavioral1
    source_party: third-party
  domains:
  - value: gateway.miradore.com
    role: Product service, relay, or distribution host; pair with endpoint process and approved tenant.
    source: https://lolrmm.io/tools/miradore/
    source_party: third-party
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
---

# Miradore Online Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Miradore%20Online%20Client). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

Miradore is a cloud device-management platform. Its Windows Online Client is installed for fuller management than MDM-only enrollment and can run approved scripts and application packages without user interaction. This card concerns the Windows client, not mobile MDM enrollment or a generic Miradore browser visit. [Miradore](https://www.miradore.com/) publishes the product; [LOLRMM](https://lolrmm.io/tools/miradore/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `MiradoreClient.exe` — Windows Online Client executable observed in independent sandbox analysis. ([third party](https://tria.ge/251015-alx6gswry6/behavioral1))

**Windows folders and paths**

- `C:\Program Files\Miradore\OnlineClient\bin\MiradoreClient.exe` — Observed client image in independent sandbox execution. ([third party](https://tria.ge/251015-alx6gswry6/behavioral1))

## Operating system support

**Windows** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

LOLRMM lists gateway.miradore.com as a platform endpoint. An independent sandbox observed DNS for gerwconline.blob.core.windows.net during client installation; that Azure Blob address is version-specific distribution context, not a universal Miradore indicator. Correlate with the Online Client image and approved tenant.

**Reviewed hostname leads**

- `gateway.miradore.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/miradore/))

## Signing certificates

No product-specific signer name or complete leaf certificate was established. Confirm Authenticode or platform code-signing metadata on the installed build before creating signer-based rules.

## Company and iconography

Miradore is a Finnish device-management vendor; its current branding is part of GoTo following the 2022 acquisition. The official Miradore site provides its wordmark and product imagery. Finnvera and acquisition coverage date Miradore Oy to 2006 in Finland.

## Analyst notes

The vendor documentation distinguishes Windows Online Client management from MDM-only enrollment. A device may be managed without this executable. For this card, confirm the exact Online Client installation, tenant, script deployment history and administrator role before attributing activity.

## TPRM intake considerations

Request managed-device categories, collection of personal/device data, script and package approval, admin SSO/MFA, tenant access and logs, data location, subprocessor and GoTo relationship, incident notice, client update process, and removal on offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [Finnvera 2010 Miradore company profile](https://www.finnvera.fi/eng/file-download/download/public/5327#page=24) (third party; founding year and country)
- [LOLRMM Miradore Online Client record](https://lolrmm.io/tools/miradore/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Windows script deployment](https://www.miradore.com/knowledge/windows/how-to-deploy-apps-and-scripts-to-windows-devices/) (first party)
- [Independent client sandbox](https://tria.ge/251015-alx6gswry6/behavioral1) (third party)
