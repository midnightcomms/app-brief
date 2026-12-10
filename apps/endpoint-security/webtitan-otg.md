---
title: WebTitan OTG
slug: webtitan-otg
category: endpoint-security
summary: Roaming WebTitan DNS filtering client with OTG 2 packages for Windows and macOS.
vendor: TitanHQ
website: https://www.titanhq.com/webtitan/
supported_os:
- name: Windows
  scope: Current WebTitan OTG 2.2.23 Windows client.
  source: https://helpdesk.webtitan.com/support/solutions/articles/4000232341-downloading-and-installing-otg-2-for-windows
  source_party: first-party
- name: macOS
  scope: OTG 2 Mac client and LaunchAgent.
  source: https://docs.titanhq.com/en/29594-deploying-otg-2-for-mac-using-intune.html
  source_party: first-party
indicators:
  binaries:
  - value: WebTitan Cloud OTG.exe
    role: Historical OTG 1 executable; excluded from current OTG 2 detection
    source: https://www.advanceduninstaller.com/WebTitan-Cloud-OTG-3251b47ce0ea02157bd90ed32a32e4b7-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\WebTitan Cloud OTG\WebTitan Cloud OTG.exe
    role: Historical OTG 1 executable; excluded from current OTG 2 detection
    source: https://www.advanceduninstaller.com/WebTitan-Cloud-OTG-3251b47ce0ea02157bd90ed32a32e4b7-application.htm
    source_party: third-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: false
platform_indicators:
  macOS:
    processes:
    - value: WebTitanCloud
      role: OTG 2 Mac agent and command-line enrollment
      source: https://docs.titanhq.com/en/29594-deploying-otg-2-for-mac-using-intune.html
      source_party: first-party
    - value: com.titanhq.otg.plist
      role: Mac launch registration
      source: https://docs.titanhq.com/en/29594-deploying-otg-2-for-mac-using-intune.html
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/WebTitanCloud.app/Contents/MacOS/WebTitanCloud
      role: OTG 2 Mac agent and command-line enrollment
      source: https://docs.titanhq.com/en/29594-deploying-otg-2-for-mac-using-intune.html
      source_party: first-party
    - value: /Library/LaunchAgents/com.titanhq.otg.plist
      role: Mac launch registration
      source: https://docs.titanhq.com/en/29594-deploying-otg-2-for-mac-using-intune.html
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T16:17:15Z'
---

# WebTitan OTG

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WebTitan%20OTG). No exact WebTitan OTG endpoint CPE was verified; the Cloud service and DNS proxy are separate components.

## Application brief

WebTitan OTG applies cloud DNS policy to laptops outside the office. OTG 2 creates a device, virtual location, and user mapping, then modifies local DNS routing and includes device identity with queries. The discontinued OTG 1 and current OTG 2 are one product lineage but use different Windows internals.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files (x86)\WebTitan Cloud OTG\WebTitan Cloud OTG.exe` | Historical OTG 1 executable; excluded from current OTG 2 detection (context only) | [third party](https://www.advanceduninstaller.com/WebTitan-Cloud-OTG-3251b47ce0ea02157bd90ed32a32e4b7-application.htm) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Applications/WebTitanCloud.app/Contents/MacOS/WebTitanCloud` | OTG 2 Mac agent and command-line enrollment | [vendor](https://docs.titanhq.com/en/29594-deploying-otg-2-for-mac-using-intune.html) |
| `/Library/LaunchAgents/com.titanhq.otg.plist` | Mac launch registration (context only) | [vendor](https://docs.titanhq.com/en/29594-deploying-otg-2-for-mac-using-intune.html) |

## Network telemetry

The Mac deployment uses an organization `RPC_URL`, for example a tenant host under `webtitancloud.com`, and an install key; Windows OTG 2 similarly enrolls to the selected WebTitan Cloud tenant. Device-aware DNS traffic and the dashboard registration are stronger evidence than a generic vendor domain. The publisher lists TCP 7771 for group sync and DNS port 53, with other ports depending on deployment.

## Signing certificates

The reviewed current OTG 2 documentation does not identify exact Windows signer or Mac Developer ID subject. Verify deployed package signatures before using certificate searches.

## Company and iconography

[TitanHQ company history](https://www.titanhq.com/about/company-history/) traces the Irish publisher to 1999. The Mac app bundle and Windows tray icon use WebTitan branding, but the tray icon may be hidden by policy.

## Analyst notes

The only exact public Windows executable path located in this review belongs to discontinued OTG 1 version 2.1.4, so its detector is disabled. Current OTG 2.2.23 Windows package identity and support are verified, but its process/image path remains a research gap. The Mac path is OTG 2-specific and produces active coverage. Do not use the OTG 1 executable to assert OTG 2 installation.

## TPRM intake considerations

**Potential risk.** The client controls DNS routing and transmits per-device browsing metadata. Incorrect policy or resolver outage can block access; install keys must be protected.

**Questions and evidence to request.** Request OTG generation and versions by OS, DNS resolver and RPC endpoints, install key rotation, device identity fields, log region and retention, bypass/failover rules, admin MFA, exception governance, update signing, and decommissioning.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:17:15Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
