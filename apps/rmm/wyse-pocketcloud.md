---
title: Wyse PocketCloud
slug: wyse-pocketcloud
vendor: Wyse Technology
website: https://www.dell.com/
summary: Historical Windows and macOS companion software that exposed a desktop to Wyse PocketCloud mobile RDP or VNC clients.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T13:14:18Z'
supported_os:
- name: Windows
  scope: PocketCloud Windows Companion and PocketCloud host/service packages, observed in 2.x installations.
  source: https://www.advanceduninstaller.com/PocketCloud-Windows-Companion-985ee1be442a70d7e9137988d4905244-application.htm
  source_party: third-party
- name: macOS
  scope: Historical PocketCloud Mac Companion for a remotely controlled Mac; exact local process and bundle path unverified.
  source: https://wyse-pocketcloud.macupdate.com/
  source_party: third-party
indicators:
  binaries:
  - value: WyseRemoteAccess.exe
    role: Windows remote-access service in observed PocketCloud and Windows Companion installations.
    source: https://www.spywareremove.com/wysepocketcloudwindowscompanion/files/
    source_party: third-party
  - value: PocketCloudService.exe
    role: Windows PocketCloud service in observed 2.x installations.
    source: https://www.spywareremove.com/wysepocketcloudwindowscompanion/files/
    source_party: third-party
  - value: WyseBrowser.exe
    role: Windows Companion location/browser component and startup process, not a SOTI Pocket Controller file.
    source: https://www.advanceduninstaller.com/PocketCloud-Windows-Companion-985ee1be442a70d7e9137988d4905244-application.htm
    source_party: third-party
  - value: PocketCloudInstallWizard.exe
    role: Windows Companion setup wizard; installer artifact is not a persistent host by itself.
    source: https://www.advanceduninstaller.com/PocketCloud-Windows-Companion-985ee1be442a70d7e9137988d4905244-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Wyse\PocketCloud Windows Companion\
    role: Observed 32-bit Windows Companion installation directory.
    source: https://www.advanceduninstaller.com/PocketCloud-Windows-Companion-985ee1be442a70d7e9137988d4905244-application.htm
    source_party: third-party
  - value: C:\Program Files (x86)\Wyse\PocketCloud\
    role: Observed alternative PocketCloud 2.8 package directory with remote-access service.
    source: https://www.advanceduninstaller.com/PocketCloud-b208ec614a48a5bfd5260a20f662b61a-application.htm
    source_party: third-party
  - value: C:\Program Files\Wyse\PocketCloud Windows Companion\
    role: Historical 32-bit Windows system installation path; architecture and user choice vary.
    source: https://www.bleepingcomputer.com/forums/t/425879/i-think-i-may-be-infected/
    source_party: third-party
    detect: false
  domains:
  - value: dell.com
    role: Current parent company website; not an exclusive PocketCloud session destination.
    source: https://i.dell.com/sites/content/corporate/secure/en/Documents/Presentation%20-%20Final.pdf
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Wyse%20PocketCloud
  scope_note: No exact NVD CPE was returned for the historical Wyse PocketCloud companion; similarly named current products are unrelated.
cve_snapshot:
  checked_utc: '2026-12-10T13:14:18Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Wyse PocketCloud

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Wyse%20PocketCloud). No exact NVD CPE was returned for the historical Wyse PocketCloud companion; similarly named current products are unrelated.

## Application brief

Wyse PocketCloud paired an iOS or Android remote desktop client with a companion program on a Windows PC or Mac. The companion could broker discovery and connection to the host desktop; the mobile client then used RDP or VNC to display and control that system. A [contemporary university setup guide](https://www.smu.edu/-/media/site/oit/servicedesk/pocketcloudrdpforipad.pdf#page=3) documents the Windows Companion install, and an [archived Mac product listing](https://wyse-pocketcloud.macupdate.com/) documents the Mac Companion and VNC configuration. This card identifies the host-side desktop software, not the mobile app or a current NAS product using the same name.

## Endpoint footprint

A [version 2.3.5 Windows Companion inventory](https://www.advanceduninstaller.com/PocketCloud-Windows-Companion-985ee1be442a70d7e9137988d4905244-application.htm) places `WyseBrowser.exe` and an install wizard under `C:\Program Files (x86)\Wyse\PocketCloud Windows Companion\`. A separate [installed-file census](https://www.spywareremove.com/wysepocketcloudwindowscompanion/files/) records `WyseRemoteAccess.exe` and `PocketCloudService.exe` in that package. A later [PocketCloud 2.8 inventory](https://www.advanceduninstaller.com/PocketCloud-b208ec614a48a5bfd5260a20f662b61a-application.htm) uses `C:\Program Files (x86)\Wyse\PocketCloud\`. Independent [service logs](https://www.bleepingcomputer.com/forums/t/569930/malware-adding-unauthorized-extensions/) show the two service names and this second path. The LOLRMM source's `pocketcontroller.exe` belongs to SOTI Pocket Controller and is intentionally excluded here.

The [Mac Companion listing](https://wyse-pocketcloud.macupdate.com/) verifies a Mac host package, but no package-specific process name or installed bundle path was corroborated; no macOS detection is issued. A Linux native companion was not established. A Linux host may still be reached through a standard VNC or RDP service, which is a separate product footprint.

## Operating system support

- **Windows:** Historical native host and service package ([Windows 2.3.5 installation](https://www.advanceduninstaller.com/PocketCloud-Windows-Companion-985ee1be442a70d7e9137988d4905244-application.htm); third party).
- **macOS:** Historical native companion plus macOS VNC configuration ([Mac product listing](https://wyse-pocketcloud.macupdate.com/); third party).

## Network telemetry

PocketCloud supported local RDP or VNC and an auto-discovery mode tied to an account. The [Mac setup instructions](https://wyse-pocketcloud.macupdate.com/) describe VNC and a Gmail-based auto-discovery flow. This review did not verify a product-exclusive relay hostname, port range, or current cloud domain. `dell.com` is parent-company context only. A detected connection should be tied to the host service image, remote source, account, and permitted support session.

## Signing certificates

The sampled `PocketCloudService.exe` and `WyseRemoteAccess.exe` entries in an [independent diagnostic log](https://www.bleepingcomputer.com/forums/t/569930/malware-adding-unauthorized-extensions/) are marked **not signed**. `DELL Inc.` appears as file-company metadata for one `WyseRemoteAccess.exe` sample, but that is not an Authenticode subject. No verified signer or leaf certificate was established for the companion binaries. Check each installed file's hash, version and signature rather than assuming Dell ownership means it is signed.

## Company and iconography

Wyse Technology was [founded in 1981](https://www.cbinsights.com/company/wyse-technology) in California, United States. [Dell announced its acquisition in 2012](https://i.dell.com/sites/content/corporate/secure/en/Documents/Presentation%20-%20Final.pdf#page=1). The [university installation guide](https://www.smu.edu/-/media/site/oit/servicedesk/pocketcloudrdpforipad.pdf#page=3) shows the historic PocketCloud name and Wyse mark on the setup screen. Dell's later ownership does not authenticate or support every legacy PocketCloud service left on a machine.

## Analyst notes

Treat `WyseRemoteAccess.exe` and `PocketCloudService.exe` as higher-value Windows host findings than the install wizard. Correlate path, version, hash, service start mode, account configuration, network listeners, and support authorization. `WyseBrowser.exe` in the PocketCloud folder supports attribution but is not itself proof of an active remote-control session. A current product also called PocketCloud may refer to unrelated hardware; require Wyse/Dell package evidence.

## TPRM intake considerations

The PocketCloud companion is a legacy remote-access path to a user desktop. A vendor intake should establish whether it is still supported, which legal entity maintains the service, whether access uses direct RDP/VNC or cloud discovery, how credentials and remote-control consent work, what data can leave the host, and what logs are retained. If current support cannot be shown, retire the service and revoke discovery accounts instead of granting a new exception.

**Intake evidence requests**

- Provide the exact host version, hash, installation source, maintenance status, and file-signature chain.
- Document account MFA, remote-control authorization, session logs, auto-discovery behavior, and offboarding.
- Map RDP/VNC exposure and any third-party relay, hosting region, encryption, and data-transfer limits.
- Verify removal of both Wyse services and associated mobile access when retiring the product.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:14:18Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No Wyse PocketCloud companion-specific malware or security-research article from the preceding six months was independently verified. Reports about the unrelated current PocketCloud hardware product are excluded.

## Sources and credits

- [University PocketCloud setup guide](https://www.smu.edu/-/media/site/oit/servicedesk/pocketcloudrdpforipad.pdf#page=3) (Third party)
- [Windows Companion 2.3.5 installed-file inventory](https://www.advanceduninstaller.com/PocketCloud-Windows-Companion-985ee1be442a70d7e9137988d4905244-application.htm) (Third party)
- [Mac Companion product listing](https://wyse-pocketcloud.macupdate.com/) (Third party)
- [Dell acquisition announcement](https://i.dell.com/sites/content/corporate/secure/en/Documents/Presentation%20-%20Final.pdf#page=1) (First party)
- [LOLRMM Pocket Cloud source lead](https://lolrmm.io/tools/pocket-cloud-wyse/) (Third party; mixed source filenames separated here)
