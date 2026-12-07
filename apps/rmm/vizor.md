---
title: VIZOR / Vector Asset Management Client
slug: vizor
category: rmm
summary: IT asset and service management platform using a Windows discovery and distribution client.
vendor: Vector Networks
website: https://www.vizor.cloud/
supported_os:
- name: Windows
  scope: Vector Asset Management Client/LANutil32 discovery and software distribution on Windows; PC-Duo Host is separate.
  source: https://www.vizor.cloud/resources/guides/VIZOR-Guide.pdf
  source_party: first-party
indicators:
  binaries:
  - value: CLBOOT32.EXE
    role: Vector Asset Management Client launcher observed in a v6.0 install.
    source: https://www.advanceduninstaller.com/Vector-Asset-Management-Client-v6_0-5b5735da73faf3a0a58c5de14d73336d-application.htm
    source_party: third-party
  - value: CLDISTSVC.EXE
    role: Legacy LANutil32 distribution service; use with Vector path and service metadata.
    source: https://www.glarysoft.com/startups/lanutil32distributionagent/cldistsvcexe/511206
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Vector\Asset Management Client\CLBOOT32.EXE
    role: Observed v6.0 Windows client launcher.
    source: https://www.advanceduninstaller.com/Vector-Asset-Management-Client-v6_0-5b5735da73faf3a0a58c5de14d73336d-application.htm
    source_party: third-party
  - value: C:\Program Files\Vector\Asset Management Client\CLBOOT32.EXE
    role: Observed v5.7 Windows client launcher.
    source: https://www.advanceduninstaller.com/Vector-Asset-Management-Client-v5_7-d529f35fb427790979fd75d3b73d5fc2-application.htm
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:02:37Z'
---

# VIZOR / Vector Asset Management Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VIZOR%20/%20Vector%20Asset%20Management%20Client). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

VIZOR is Vector Networks’ IT asset, software asset and service-management platform. Its older Vector Asset Management Client, formerly LANutil32, gathers inventory and supports software distribution through a Windows service. VIZOR can invoke remote control through the separate PC-Duo client; the Vector discovery client itself is not evidence that PC-Duo is installed. This distinction keeps the presence hunt scoped to VIZOR/Vector management rather than every remote-control product in the vendor portfolio. [Vector Networks](https://www.vizor.cloud/) publishes the product; [LOLRMM](https://lolrmm.io/tools/vizor/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `CLBOOT32.EXE` — Vector Asset Management Client launcher observed in a v6.0 install. ([third party](https://www.advanceduninstaller.com/Vector-Asset-Management-Client-v6_0-5b5735da73faf3a0a58c5de14d73336d-application.htm))
- `CLDISTSVC.EXE` — Legacy LANutil32 distribution service; use with Vector path and service metadata. ([third party](https://www.glarysoft.com/startups/lanutil32distributionagent/cldistsvcexe/511206))

**Windows folders and paths**

- `C:\Program Files (x86)\Vector\Asset Management Client\CLBOOT32.EXE` — Observed v6.0 Windows client launcher. ([third party](https://www.advanceduninstaller.com/Vector-Asset-Management-Client-v6_0-5b5735da73faf3a0a58c5de14d73336d-application.htm))
- `C:\Program Files\Vector\Asset Management Client\CLBOOT32.EXE` — Observed v5.7 Windows client launcher. ([third party](https://www.advanceduninstaller.com/Vector-Asset-Management-Client-v5_7-d529f35fb427790979fd75d3b73d5fc2-application.htm))

## Operating system support

**Windows** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

The Vector Discovery Client uploads inventory to a customer-chosen VIZOR/Vector Discovery Server, frequently an IIS HTTPS endpoint. The vendor guide says the server and port are configurable; vizor.cloud is a product site, not a universal agent destination. Resolve the assigned server from client configuration and compare with approved management infrastructure.

## Signing certificates

Windows file databases and LOLRMM report `Vector Networks Limited` as PE company metadata for CLBOOT32.EXE; that does not prove an Authenticode signature. No verified signer name or complete leaf certificate was established. Inspect the signature of the installed client build before writing a signer-based rule.

## Company and iconography

Vector Networks develops VIZOR and is headquartered in Atlanta, United States, with Canadian and UK operations. A 2013 industry vendor profile gives 1992 as the company founding year. VIZOR branding is distinct from Vector’s PC-Duo remote-support product and from the unrelated Irish company also named Vizor.

## Analyst notes

The observed executable names and paths correspond to older LANutil32/Vector Asset Management Client releases; newer cloud deployments may use different discovery architecture. Confirm installed product/version, service ImagePath, inventory upload server, software distribution rights and whether a separate PC-Duo Host is installed before attributing remote desktop activity.

## TPRM intake considerations

Request clarity on hosted versus on-prem VIZOR deployment, inventories and software metering collected, software distribution/change approvals, agent service privileges, remote-control integration and PC-Duo licensing, administrator authentication, tenant boundaries, retention, data location, incident notice and legacy-client upgrade or removal plan.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:02:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [LOLRMM VIZOR / Vector Asset Management Client record](https://lolrmm.io/tools/vizor/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [VIZOR company and product](https://www.vizor.cloud/content/company/about-vizor/) (first party)
- [Vector client management guide](https://www.vizor.cloud/resources/guides/VIZOR-Guide.pdf) (first party)
- [Vector client v6.0 inventory](https://www.advanceduninstaller.com/Vector-Asset-Management-Client-v6_0-5b5735da73faf3a0a58c5de14d73336d-application.htm) (third party)
- [Vector client v5.7 inventory](https://www.advanceduninstaller.com/Vector-Asset-Management-Client-v5_7-d529f35fb427790979fd75d3b73d5fc2-application.htm) (third party)
- [Company founding profile](https://www.vector-networks.com/resources/Asset-Management-Mid-Market-Vendor-Landscape.pdf#page=24) (third party)
