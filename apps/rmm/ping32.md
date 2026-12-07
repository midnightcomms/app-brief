---
title: Ping32
slug: ping32
category: rmm
summary: Enterprise endpoint management and monitoring suite with remote assistance, policy control, and
  data protection.
vendor: Shandong Anzai Information Technology Co., Ltd.
website: https://www.nsecsoft.com/en/
supported_os:
- name: Windows
  scope: Documented NSecRTS endpoint agent and local service artifacts in observed Windows deployments.
  source: https://www.seqrite.com/blog/indian-income-tax-themed-phishing-campaign-targets-local-businesses/
  source_party: third-party
- name: macOS
  scope: Publisher brochure advertises macOS UEM coverage; package-specific executable and path are not
    established.
  source: https://www.nsecsoft.com/en/wp-content/uploads/2025/10/NSecsoft-Ping32-DLP-UEM-DES-FileLink.pdf
  source_party: first-party
- name: Linux
  scope: Publisher brochure advertises Linux UEM coverage; package-specific executable and path are not
    established.
  source: https://www.nsecsoft.com/en/wp-content/uploads/2025/10/NSecsoft-Ping32-DLP-UEM-DES-FileLink.pdf
  source_party: first-party
indicators:
  binaries:
  - value: NSecRTS.exe
    role: Ping32 endpoint agent service in observed Windows installations.
    source: https://www.seqrite.com/blog/indian-income-tax-themed-phishing-campaign-targets-local-businesses/
    source_party: third-party
  - value: NSecDs.exe
    role: Additional executable observed by LOLRMM; retained as context until separately verified.
    source: https://lolrmm.io/tools/ping32/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Common Files\NSEC\
    role: Observed Windows Ping32 agent directory; compare binary and signer.
    source: https://www.seqrite.com/blog/indian-income-tax-themed-phishing-campaign-targets-local-businesses/
    source_party: third-party
  - value: C:\Program Files (x86)\Common Files\NSEC\
    role: Observed 32-bit Windows Ping32 agent directory.
    source: https://www.seqrite.com/blog/indian-income-tax-themed-phishing-campaign-targets-local-businesses/
    source_party: third-party
  - value: C:\Program Files (x86)\Common Files\NSEC\Data\
    role: Collection and configuration data in one analyzed build; context only.
    source: https://www.seqrite.com/blog/indian-income-tax-themed-phishing-campaign-targets-local-businesses/
    source_party: third-party
    detect: false
  - value: C:\Program Files (x86)\Common Files\NSecAgent\
    role: Another LOLRMM-observed package directory; not independently mapped to a current build.
    source: https://lolrmm.io/tools/ping32/
    source_party: third-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: Ping32 RMM and ValleyRAT
  url: https://www.netresec.com/?month=2026-06&page=Blog&post=Ping32-RMM-and-ValleyRAT
  published_utc: '2026-06-25'
  scope_note: Netresec found a Ping32 NSecRTS.exe instance deployed by a VBScript/dropper chain. Its infrastructure
    overlap with ValleyRAT does not prove a named-actor attribution or a vendor compromise.
updated: '2026-12-07'
updated_utc: '2026-12-07T04:02:41Z'
---

# Ping32

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ping32). No exact NVD CPE for the Ping32 endpoint suite was established from reviewed public indexes; do not map unrelated NSecsoft or similarly named products.

## Application brief

[Ping32](https://www.nsecsoft.com/en/uem) is Shandong Anzai Information Technology's client/server endpoint management and data-security suite. Its console can inventory devices, enforce software and device policies, perform remote assistance and screen monitoring, distribute software, and protect or back up files. These capabilities make it an RMM/UEM and a high-privilege monitoring product. [LOLRMM](https://lolrmm.io/tools/ping32/) catalogs its dual-use artifacts; [publisher documentation](https://www.nsecsoft.com/en/docs/ping32/start/endpoints) independently describes the endpoint controls.

## Endpoint footprint

The Windows service executable `NSecRTS.exe` is corroborated by [Netresec's June 2026 analysis](https://www.netresec.com/?month=2026-06&page=Blog&post=Ping32-RMM-and-ValleyRAT) and [Seqrite's install analysis](https://www.seqrite.com/blog/indian-income-tax-themed-phishing-campaign-targets-local-businesses/). Seqrite found it registered under the misleading display name `Windows Real-time Protection Service`, installed with supporting binaries in `C:\Program Files\Common Files\NSEC` and `C:\Program Files (x86)\Common Files\NSEC`. The generated process hunt requires the executable plus one of those NSEC directory prefixes. The same report describes a `Data` collection directory. [LOLRMM](https://lolrmm.io/tools/ping32/) additionally lists `NSecDs.exe`, `PCinfo.dll`, `nFsFlt32.sys` and `NSOutlookAddin32.dll`; these module, driver and secondary-process names are context until confirmed against the local version. The vendor's [server installation directory](https://www.nsecsoft.com/en/course/server-installation-directory.html) is a different component and is excluded from agent path rules.

The publisher advertises macOS and Linux support, but this review did not establish an exact Mac or Linux resident executable or installation path. Those platform footprints remain research gaps and generate no process or path detections.

## Operating system support

The publisher's [UEM brochure](https://www.nsecsoft.com/en/wp-content/uploads/2025/10/NSecsoft-Ping32-DLP-UEM-DES-FileLink.pdf) advertises **Windows, macOS and Linux** coverage. The reviewed executable and install paths are Windows observations. No product-scoped macOS or Linux process/path was independently established, so those OS claims do not generate detections here. Confirm edition and agent availability with the supplier.

## Network telemetry

Ping32 agents connect to organization-configured servers. Netresec observed a hostile deployment using HTTP on several TCP ports and UDP 18987 to `143.92.37.168`; these are June 2026 campaign IOCs, not Ping32's standard cloud service. [LOLRMM](https://lolrmm.io/tools/ping32/) reports `cloud.nsecsoft.com:8987` as a dynamic resolver, but a separate current product source did not verify that behavior, so it is context only and no generic domain rule is generated. Derive the authorized management destination from the endpoint's configuration and approved tenant.

## Signing certificates

[Seqrite](https://www.seqrite.com/blog/indian-income-tax-themed-phishing-campaign-targets-local-businesses/) observed a Ping32 installer signed by **Shandong Anzai Information Technology CO.,Ltd** in a 2025 malicious-delivery chain. [LOLRMM](https://lolrmm.io/tools/ping32/) lists the same signer spelling and a 2026 sample under **Shandong Anzai Information Technology Co., Ltd.**, plus historical **NSecsoft(Jinan) Co., Ltd.** The catalog does not have a verified SHA-256 leaf certificate for the installed `NSecRTS.exe`; a signer alone is not an authorization decision. Validate the local PE chain, file hash, tenant and installer provenance.

## Company and iconography

The [publisher's Ping32 page](https://www.nsecsoft.com/en/uem) identifies NSecsoft/Shandong Anzai as the product supplier and is the primary icon and logo reference. A [third-party Chinese business listing](https://nsecsoft1.cn.b2b168.com/home.aspx) reports the Shandong Anzai entity established in **2014** in **Jinan, Shandong, China**; treat that as an external business-registration lead requiring contract verification, not a Ping32 product launch date. The product's English [brochure](https://www.nsecsoft.com/en/wp-content/uploads/2025/10/NSecsoft-Ping32-DLP-UEM-DES-FileLink.pdf) describes UEM and DLP capabilities; request the actual contracting entity and data-processing locations.

## Analyst notes

[Netresec](https://www.netresec.com/?month=2026-06&page=Blog&post=Ping32-RMM-and-ValleyRAT) traced one VBScript/dropper chain to `NSecRTS.exe` and reported an overlapping ValleyRAT server; the article explicitly says the overlap is insufficient for confident actor attribution. An authorized Ping32 installation is not malicious by name. Investigate origin, service creation, timestamp, signer, management server, remote commands, screenshots and policy changes. The campaign IPs should remain time-bounded threat IOCs rather than catalog-wide application-presence destinations.

## TPRM intake considerations

**Potential risk.** Ping32 can capture screens, audit user behavior, deploy software, control storage devices and back up or encrypt files. That creates employee privacy, privileged-control, data residency and key-management exposure. Its [endpoint documentation](https://www.nsecsoft.com/en/docs/ping32/start/endpoints) describes live screen view, remote assistance, audit records and power control.

**Request for intake.** Verify the legal contracting entity and support chain, product edition and OS agents, server hosting and data regions, employee notice and lawful monitoring basis, retention/deletion of screens and audit logs, DLP keys and recovery, network architecture, MFA and delegated admin roles, remote-session consent, software deployment approval, certificate validation, vulnerability disclosure and incident notice. Test uninstall and agent tamper controls on a pilot device; confirm whether all endpoint telemetry can be exported for independent investigation.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:54:39Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Ping32 RMM and ValleyRAT](https://www.netresec.com/?month=2026-06&page=Blog&post=Ping32-RMM-and-ValleyRAT) — published June 25, 2026. Netresec identified a Ping32 `NSecRTS.exe` deployment through a malicious VBScript/dropper chain and a ValleyRAT infrastructure overlap. The evidence does not establish publisher compromise or confident Silver Fox attribution.

## Credits and sources

- [LOLRMM Ping32 research record](https://lolrmm.io/tools/ping32/) (Third party; source lead)
- [NSecsoft endpoint documentation](https://www.nsecsoft.com/en/docs/ping32/start/endpoints) (First party; product capabilities)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (Third party)
