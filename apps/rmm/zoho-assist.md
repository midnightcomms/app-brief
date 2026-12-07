---
title: Zoho Assist
slug: zoho-assist
category: rmm
summary: Cloud remote-support and unattended-access platform with endpoint services and relay connectivity.
vendor: Zoho Corporation
website: https://www.zoho.com/assist/
supported_os:
- name: Windows
  scope: Attended customer support or persistent unattended Zoho Assist service.
  source: https://www.zoho.com/assist/system-requirements.html
  source_party: first-party
- name: macOS
  scope: Zoho Assist attended customer session or unattended endpoint installation; resident path not verified.
  source: https://www.zoho.com/assist/system-requirements.html
  source_party: first-party
- name: Linux
  scope: Zoho Assist attended session or X Window-enabled unattended endpoint; resident path not verified.
  source: https://www.zoho.com/assist/system-requirements.html
  source_party: first-party
indicators:
  binaries:
  - value: ZAService.exe
    role: Windows unattended support service reported in a customer deployment.
    source: https://help.zoho.com/portal/ar/community/topic/configuration-manager-malware-detected-alert-malware-detection-alert-for-collection-all-desktop-and-server-clients
    source_party: third-party
  - value: ZohoURSService.exe
    role: Unattended remote support service companion.
    source: https://help.zoho.com/portal/ar/community/topic/configuration-manager-malware-detected-alert-malware-detection-alert-for-collection-all-desktop-and-server-clients
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\ZohoMeeting\UnAttended\ZohoMeeting\ZAService.exe
    role: Observed unattended service file path in customer endpoint telemetry.
    source: https://help.zoho.com/portal/ar/community/topic/configuration-manager-malware-detected-alert-malware-detection-alert-for-collection-all-desktop-and-server-clients
    source_party: third-party
  - value: C:\Program Files (x86)\ZohoMeeting\UnAttended\ZohoMeeting\ZohoURSService.exe
    role: Observed companion service in same deployment.
    source: https://help.zoho.com/portal/ar/community/topic/configuration-manager-malware-detected-alert-malware-detection-alert-for-collection-all-desktop-and-server-clients
    source_party: third-party
  domains:
  - value: assist.zoho.com
    role: Product service, relay, or distribution host; pair with endpoint process and approved tenant.
    source: https://lolrmm.io/tools/zoho-assist/
    source_party: third-party
  - value: gateway.zohoassist.com
    role: Product service, relay, or distribution host; pair with endpoint process and approved tenant.
    source: https://lolrmm.io/tools/zoho-assist/
    source_party: third-party
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
---

# Zoho Assist

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Zoho%20Assist). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

Zoho Assist enables attended support sessions and persistent unattended access through a browser/desktop technician console and endpoint components. The unattended Windows client uses a service, which can grant remote desktop, file transfer and system-level support privileges to authorized technicians. [Zoho Corporation](https://www.zoho.com/assist/) publishes the product; [LOLRMM](https://lolrmm.io/tools/zoho-assist/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `ZAService.exe` — Windows unattended support service reported in a customer deployment. ([third party](https://help.zoho.com/portal/ar/community/topic/configuration-manager-malware-detected-alert-malware-detection-alert-for-collection-all-desktop-and-server-clients))
- `ZohoURSService.exe` — Unattended remote support service companion. ([third party](https://help.zoho.com/portal/ar/community/topic/configuration-manager-malware-detected-alert-malware-detection-alert-for-collection-all-desktop-and-server-clients))

**Windows folders and paths**

- `C:\Program Files (x86)\ZohoMeeting\UnAttended\ZohoMeeting\ZAService.exe` — Observed unattended service file path in customer endpoint telemetry. ([third party](https://help.zoho.com/portal/ar/community/topic/configuration-manager-malware-detected-alert-malware-detection-alert-for-collection-all-desktop-and-server-clients))
- `C:\Program Files (x86)\ZohoMeeting\UnAttended\ZohoMeeting\ZohoURSService.exe` — Observed companion service in same deployment. ([third party](https://help.zoho.com/portal/ar/community/topic/configuration-manager-malware-detected-alert-malware-detection-alert-for-collection-all-desktop-and-server-clients))

**macOS evidence gap.** The publisher supports macOS, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No macOS process/path detection is generated.

**Linux evidence gap.** The publisher supports Linux, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No Linux process/path detection is generated.

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

Zoho documents region-specific Assist relay and firewall domains; assist.zoho.com and gateway.zohoassist.com are representative control-plane hosts, while EU/India/Australia/China tenants use different regional names. A visit to assist.zoho.com alone could be a technician browser session, so pair with an unattended service process and assigned organization.

**Reviewed hostname leads**

- `assist.zoho.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/zoho-assist/))
- `gateway.zohoassist.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/zoho-assist/))

## Signing certificates

A reviewed source reports the signer name **ZOHO Corporation Private Limited** for a product sample ([source](https://lolrmm.io/tools/zoho-assist/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

Zoho originated in India in 1996 as AdventNet and later adopted the Zoho name. Zoho Corporation publishes the Assist product with the Zoho multicolor identity; older Windows artifacts may retain ZohoMeeting names. Country of origin describes the company, not data residency for every tenant.

## Analyst notes

Inspect how the service was enrolled, the operator account, session start/stop records, consent prompts, file-transfer logs and the regional relay endpoint. The vendor supports macOS and Linux endpoints, but this brief has no verified resident process/path for those platforms; do not reuse Windows names there.

## TPRM intake considerations

Request technician MFA/SSO, RBAC and session approval, unattended access scope, recordings and retention, data residency by tenant region, file/clipboard permissions, subprocessor list, incident notice, agent update process, and decommission steps that revoke the device enrollment.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [LOLRMM Zoho Assist record](https://lolrmm.io/tools/zoho-assist/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Zoho Assist product](https://www.zoho.com/assist/) (first party)
- [Zoho Assist firewall requirements](https://www.zoho.com/assist/kb/firewall-configuration.html) (first party)
- [Customer endpoint process report](https://help.zoho.com/portal/ar/community/topic/configuration-manager-malware-detected-alert-malware-detection-alert-for-collection-all-desktop-and-server-clients) (third party)
