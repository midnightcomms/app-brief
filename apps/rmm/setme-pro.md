---
title: SetMe PRO
slug: setme-pro
vendor: Techinline Ltd.
website: https://www.setme.net/
summary: Attended and unattended remote support with endpoint client, remote desktop and file transfer.
category: rmm
supported_os:
- name: Windows
  scope: Installed unattended SetMe client and support sessions.
  source: https://www.setme.net/Unattended-access
  source_party: first-party
- name: macOS
  scope: Vendor supports attended and unattended Mac access.
  source: https://www.setme.net/Unattended-access
  source_party: first-party
indicators:
  binaries:
  - value: SetMe_Client.exe
    role: Unattended Windows client executable in LOLRMM sample.
    source: https://lolrmm.io/tools/setme-pro/
    source_party: third-party
  - value: tinUnattendedModule.exe
    role: Versioned unattended module in LOLRMM sample; context only until an exact versioned path is
      reviewed.
    source: https://lolrmm.io/tools/setme-pro/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Techinline Ltd\SetMe Unattended\Client\SetMe_Client.exe
    role: Windows unattended client path.
    source: https://lolrmm.io/tools/setme-pro/
    source_party: third-party
  - value: C:\Program Files (x86)\Techinline Ltd\SetMe Unattended\Module\
    role: Versioned module root; context only.
    source: https://lolrmm.io/tools/setme-pro/
    source_party: third-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# SetMe PRO

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=setme%20pro). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

SetMe PRO is Techinline’s newer remote-support service. It supports attended sessions launched by a user and unattended access installed for technicians, with desktop control, file transfer and session management. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

LOLRMM identifies `SetMe_Client.exe` in `C:\Program Files (x86)\Techinline Ltd\SetMe Unattended\Client\` and versioned `tinUnattendedModule.exe` under `Module`. The vendor confirms unattended deployment on Windows and macOS. No fixed Mac process/path was verified, so Mac support is listed with that endpoint research gap.

## Operating system support

Windows: Installed unattended SetMe client and support sessions.; macOS: Vendor supports attended and unattended Mac access.

## Network telemetry

The product uses Techinline-managed account and support infrastructure. The public `setme.net` and `set.me` sites alone are not proof of an agent connection; inspect local destination telemetry and the approved account/tenant.

## Signing certificates

LOLRMM reports `Techinline Ltd` as signer for one Windows client sample with an Entrust-issued certificate whose listed expiry was October 2026. This signer is sample-scoped; inspect the currently installed file for an updated chain.

## Company and iconography

Techinline says it started in 2006 and is founder-owned with headquarters in Toronto, Canada. Its SetMe site supplies the current orange/blue support iconography and product mark.

## Analyst notes

Unattended support can be retained after a one-time helpdesk interaction. Verify the tenant account, install consent, local service, technician access and session logs before classifying a detected client.

## TPRM intake considerations

Request technician SSO/MFA, unattended deployment approval, end-user consent, session recording and retention, file-transfer controls, tenant separation, support access, data residency, breach response and offboarding removal.

**Intake evidence requests**

- Which Techinline account owns unattended SetMe clients and who may connect?
- Show end-user consent, technician MFA and session recording/file-transfer policy.
- What session metadata or content is retained and where is it processed?
- How are unattended modules and account permissions revoked after support ends?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [SetMe PRO static research](https://lolrmm.io/tools/setme-pro/) (Third Party)
- [SetMe unattended access](https://www.setme.net/Unattended-access) (First Party)
- [Techinline company](https://www.techinline.com/AboutUs/Company) (First Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
