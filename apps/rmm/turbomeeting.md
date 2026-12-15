---
title: TurboMeeting
slug: turbomeeting
vendor: RHUB Communications, Inc.
website: https://www.rhubcom.com/
summary: R-HUB remote-support and conferencing client for customer-hosted or hosted meeting servers.
category: rmm
supported_os:
- name: Windows
  scope: Native TurboMeeting client and TurboMeetingStarter launcher.
  source: https://www.rhubcom.com/v5/support.html
  source_party: first-party
- name: macOS
  scope: Native client and MACStarter launcher; remote-access host capability varies by release.
  source: https://www.rhubcom.com/v5/support.html
  source_party: first-party
indicators:
  binaries:
  - value: TurboMeeting.exe
    role: Windows meeting and remote-support client; explicitly named in vendor integration guide
    source: https://www.rhubcom.com/v5/integration.html
    source_party: first-party
  - value: TurboMeetingStarter.exe
    role: Windows meeting launcher download, not evidence of a persistent installation
    source: https://www.rhubcom.com/user_reference/RHUBUserManual.pdf#page=13
    source_party: first-party
    detect: false
  - value: PCStarter.exe
    role: TurboSupport Windows launcher in historical version 3.0.561
    source: https://www.advanceduninstaller.com/TurboSupport-da5ef645ff61a1539c4e287d1255847d-application.htm
    source_party: third-party
    detect: false
  - value: TMLauncher.exe
    role: TurboSupport Windows launcher in historical version 3.0.561
    source: https://www.advanceduninstaller.com/TurboSupport-da5ef645ff61a1539c4e287d1255847d-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Documents and Settings\Administrator\Application Data\TurboMeeting\TurboMeeting\TurboMeeting.exe
    role: Vendor example path from a legacy Windows build; use for historical triage only
    source: https://www.rhubcom.com/v5/integration.html
    source_party: first-party
    detect: false
  - value: C:\Users\{user}\AppData\Roaming\TurboSupport\TurboMeeting\
    role: Historical TurboSupport 3.0.561 per-user installation; edition-specific
    source: https://www.advanceduninstaller.com/TurboSupport-da5ef645ff61a1539c4e287d1255847d-application.htm
    source_party: third-party
    detect: false
  domains:
  - value: turbomeet.com
    role: Vendor sample meeting-server address, not a universal service endpoint
    source: https://www.rhubcom.com/v5/integration.html
    source_party: first-party
    detect: false
  - value: rhubcom.com
    role: Vendor public website and support domain; no agent role established
    source: https://www.rhubcom.com/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:rhubcom:turbomeeting:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TurboMeeting
  scope_note: NVD associates this family with older TurboMeeting server-side vulnerabilities; the mapping does not
    by itself establish that a Windows or macOS client is affected.
cve_snapshot:
  checked_utc: '2026-12-07T13:52:43Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
  count_status: unknown
  count_note: The NVD API returned HTTP 429 during this review, so a complete six-month CPE query could not be verified.
updated: '2026-12-15'
updated_utc: '2026-12-15T20:19:36Z'
platform_indicators:
  macOS:
    processes:
    - value: MACStarter
      role: Mac meeting launcher used to download and start the client; not a persistent agent
      source: https://www.rhubcom.com/user_reference/RHUBUserManual.pdf#page=13
      source_party: first-party
    paths: []
---

# TurboMeeting

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:rhubcom:turbomeeting:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TurboMeeting). NVD associates this family with older TurboMeeting server-side vulnerabilities; the mapping does not by itself establish that a Windows or macOS client is affected.

## Application brief

TurboMeeting is R-HUB’s client for interactive meetings, remote support and remote access through a customer-operated appliance or hosted meeting server. The operator starts or joins a session with a meeting server address and credentials or meeting ID. The integration guide distinguishes meeting type 1 (remote support) from type 2 (remote access). For endpoint hunting, distinguish a temporary attendee launcher from the installed client and from a remotely accessible host. The appliance/server CVE family is a separate deployment surface from Windows or macOS clients.

## Endpoint footprint

The vendor integration guide explicitly names `TurboMeeting.exe` for Windows and shows a legacy per-user path; that example uses an old Windows profile layout and is context only. The vendor manual names `TurboMeetingStarter.exe` and `MACStarter` as launch downloads. A third-party Windows inventory for historical TurboSupport 3.0.561 names `PCStarter.exe`, `TMLauncher.exe`, and its Roaming folder; these names are edition/version scoped and are not promoted as current detections. On macOS the vendor documents `~/.TurboMeeting/TurboMeeting.property` as a file that locates the client executable. No current Mac executable basename or standard app bundle path was verified.

## Operating system support

- **Windows:** Native TurboMeeting client and TurboMeetingStarter launcher. ([source](https://www.rhubcom.com/v5/support.html), First party).
- **macOS:** Native client and MACStarter launcher; remote-access host capability varies by release. ([source](https://www.rhubcom.com/v5/support.html), First party).
- **Linux:** Browser viewing only in the vendor support matrix; no Linux desktop agent or remote-control host was established ([source](https://www.rhubcom.com/v5/support.html), First party).

## Network telemetry

TurboMeeting communicates with the meeting server address configured by the deploying organization. The vendor integration guide permits server ports 80, 443 or 8889 in its command-file workflow. `turbomeet.com` is only its sample server address and `rhubcom.com` is a publisher website; neither is a reliable global agent destination. Hunt for the named process reaching an approved server/port and compare that destination to the organization’s R-HUB appliance or hosting contract.

## Signing certificates

A third-party historical sample lists `RHUB Communications, Inc.` as signer of `TurboMeetingStarter.exe` with a Symantec-issued certificate valid 2015–2018. This is signer-name evidence for that older launcher, not proof that current clients share its certificate or that a signature is currently valid. Verify the installed build’s signature, timestamp, issuer and chain locally before signer-based enforcement.

## Company and iconography

R-HUB Communications, Inc. says it was established in 2005 and is headquartered in San Jose, California, United States. The company describes both appliance and hosted collaboration products, and the client can be branded for resellers, so visible branding can differ. The vendor manual depicts the TurboMeeting desktop shortcut as an orange sun-like mark and also shows R-HUB branding in the client; record the tenant or reseller edition during intake.

## Analyst notes

A hit on `TurboMeeting.exe` suggests installed or active client use, but does not itself prove an unattended host or unauthorized session. Correlate command line, interactive logon, installer provenance, parent process, destination server and actual session timing. The sample addresses and historical folders are context-only. Some deployments use customer-controlled appliance domains or private IPs, so a vendor-domain-only hunt will miss them.

## TPRM intake considerations

Ask whether the deployment is an on-premises appliance or hosted service; identify the hosting entity, data residency and administrator of the meeting server. Obtain current supported client and appliance versions, patch and signing policy, SSO/MFA, session consent, unattended-access controls, role separation, recording and file-transfer defaults, logging/export retention, encryption details, subcontractors and incident notification terms. Assess appliance exposure and any older TurboMeeting server CVEs separately from the desktop client; verify remote-access host support for the contracted macOS release.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-15 through 2026-12-15 UTC and associated with the mapped CPE family; checked 2026-12-15T20:09:59Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six months was verified in this review. This does not establish absence of abuse. NVD lists older 2024 TurboMeeting server-side CVEs, which fall outside this page’s six-month publication table and do not automatically apply to the desktop client ([NVD CVE-2024-38287](https://nvd.nist.gov/vuln/detail/CVE-2024-38287), [NVD CVE-2024-38288](https://nvd.nist.gov/vuln/detail/CVE-2024-38288)).

## Sources and credits

- [Product or indicator evidence](https://www.rhubcom.com/) (First party)
- [Product or indicator evidence](https://www.rhubcom.com/v5/integration.html) (First party)
- [Product or indicator evidence](https://www.rhubcom.com/user_reference/RHUBUserManual.pdf#page=13) (First party)
- [Product or indicator evidence](https://www.rhubcom.com/v5/support.html) (First party)
- [Product or indicator evidence](https://www.rhubcom.com/v5/about-us.html) (First party)
- [Product or indicator evidence](https://www.advanceduninstaller.com/TurboSupport-da5ef645ff61a1539c4e287d1255847d-application.htm) (Third party)
- [Product or indicator evidence](https://www.herdprotect.com/turbomeetingstarter.exe-cd1befc9a275ec9e0190c0d1e45dc2663f733973.aspx) (Third party)
- [Product or indicator evidence](https://nvd.nist.gov/vuln/detail/CVE-2024-38287) (Third party)
- [Product or indicator evidence](https://nvd.nist.gov/vuln/detail/CVE-2024-38288) (Third party)
- [LOLRMM TurboMeeting record](https://lolrmm.io/tools/turbomeeting/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
