---
title: ScreenMeet Remote Support
slug: screenmeet
vendor: ScreenMeet, Inc.
website: https://www.screenmeet.com/
summary: Attended and pre-installed remote support client integrated with service desks.
category: rmm
supported_os:
- name: Windows
  scope: Remote support executable and optional preinstalled MSI.
  source: https://docs.screenmeet.com/v1/docs/deploying-a-pre-installed-client
  source_party: first-party
- name: macOS
  scope: ScreenMeetSupport app and optional managed deployment.
  source: https://docs.screenmeet.com/docs/screenmeet-enterprise-deployment-guide
  source_party: first-party
- name: Linux
  scope: Vendor preinstalled DEB package for supported distributions; runtime name unverified.
  source: https://docs.screenmeet.com/v1/docs/deploying-a-pre-installed-client
  source_party: first-party
indicators:
  binaries:
  - value: ScreenMeetSupport.exe
    role: Windows remote support client
    source: https://docs.screenmeet.com/docs/screenmeet-enterprise-deployment-guide
    source_party: first-party
  - value: ScreenMeet.Support.exe
    role: Alternate Windows name observed by LOLRMM; edition/version to verify
    source: https://lolrmm.io/tools/screenmeet/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: screenmeet.com
    role: Broad ScreenMeet service domain, includes website and console
    source: https://docs.screenmeet.com/docs/screenmeet-enterprise-deployment-guide
    source_party: first-party
    detect: false
  - value: scrn.mt
    role: ScreenMeet service domain family, not agent-exclusive
    source: https://docs.screenmeet.com/docs/screenmeet-enterprise-deployment-guide
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ScreenMeet%20Remote%20Support
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:44:31Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:44:31Z'
platform_indicators:
  macOS:
    processes:
    - value: ScreenMeetSupport
      role: Mac application name; runtime process to verify
      source: https://docs.screenmeet.com/docs/screenmeet-enterprise-deployment-guide
      source_party: first-party
      detect: false
    paths: []
  Linux:
    processes: []
    paths: []
---

# ScreenMeet Remote Support

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ScreenMeet%20Remote%20Support). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

ScreenMeet provides technician-led remote support integrated with help-desk workflows. An end user can run an attended client, or an enterprise can preinstall a client for repeat support. The deployment guide distinguishes Windows, macOS and Linux packages and documents macOS screen-recording and accessibility permissions.

## Endpoint footprint

The vendor enterprise guide explicitly names Windows `ScreenMeetSupport.exe` and macOS `ScreenMeetSupport.app`; LOLRMM has an alternate dotted Windows name whose edition scope is unconfirmed. The vendor preinstall guide includes Linux DEB deployment, but this review found no stable Linux runtime name or absolute path. Support logs on Windows and Mac are data locations, not executable paths.

## Operating system support

- **Windows:** Remote support executable and optional preinstalled MSI. ([source](https://docs.screenmeet.com/v1/docs/deploying-a-pre-installed-client), First party).
- **macOS:** ScreenMeetSupport app and optional managed deployment. ([source](https://docs.screenmeet.com/docs/screenmeet-enterprise-deployment-guide), First party).
- **Linux:** Vendor preinstalled DEB package for supported distributions; runtime name unverified. ([source](https://docs.screenmeet.com/v1/docs/deploying-a-pre-installed-client), First party).

## Network telemetry

The enterprise deployment guide requires outbound UDP/TCP 443 and access to the `screenmeet.com` and `scrn.mt` families for WebRTC support. These domains serve several roles and should be paired with the client process, active support ticket and session records.

## Signing certificates

A current Windows Authenticode subject or Mac Developer ID was not established in reviewed documents. Verify the installed release and avoid assuming the company name is the signing certificate.

## Company and iconography

ScreenMeet’s official history dates the company to 2015; its press material describes US enterprise support operations. The product uses ScreenMeet’s blue/teal remote-support mark in the vendor site and client documentation.

## Analyst notes

Look for installation of the preinstalled client, its launch in relation to a service ticket, and any macOS screen-capture permissions. Network WebRTC traffic alone can represent browser support activity and is not enough to establish unattended agent presence.

## TPRM intake considerations

Ask for technician MFA and role controls, ticket/session linkage, attended consent, unattended enrollment/revocation, recording/retention, clipboard and file-transfer permissions, screen data routing, WebRTC relay geography and endpoint package signing. Verify the Linux support matrix and macOS TCC approval method.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:44:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.screenmeet.com/) (First party)
- [Product or indicator evidence](https://www.screenmeet.com/about) (First party)
- [Product or indicator evidence](https://www.screenmeet.com/press-releases/screenmeet-announces-growth-and-series-b-investment-from-salesforce-ventures) (First party)
- [Product or indicator evidence](https://docs.screenmeet.com/docs/remote-support-requirements) (First party)
- [Product or indicator evidence](https://docs.screenmeet.com/v1/docs/deploying-a-pre-installed-client) (First party)
- [Product or indicator evidence](https://docs.screenmeet.com/docs/screenmeet-enterprise-deployment-guide) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/screenmeet/) (Third party)
- [LOLRMM ScreenMeet Remote Support record](https://lolrmm.io/tools/screenmeet/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
