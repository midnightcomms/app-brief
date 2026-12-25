---
title: Windows App
slug: windows-app
category: remote-access
summary: Microsoft remote desktop client for Windows 365, Azure Virtual Desktop, Dev Box, Remote Desktop Services, and PCs.
vendor: Microsoft
website: https://learn.microsoft.com/en-us/windows-app/overview
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store Windows App package 9N1F85V9T8BN; predecessor Remote Desktop client is separate.
  source: https://learn.microsoft.com/en-us/windows-app/overview
  source_party: first-party
- name: macOS
  scope: Native Windows App for Mac, App Store item 1295203466; distinct from Windows Store package 9N1F85V9T8BN.
  source: https://apps.apple.com/in/app/windows-app/id1295203466
  source_party: third-party
indicators:
  binaries:
  - value: Windows365.exe
    role: Windows Store app executable in Microsoft's kiosk configuration; require Windows365 package path
    source: https://techcommunity.microsoft.com/blog/Windows-ITPro-blog/connect-to-cloud-pcs-from-windows-10-kiosks-using-windows-app/4274384
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\MicrosoftCorporationII.Windows365_
    role: Version-independent prefix of Windows App Store package used in Microsoft's Windows kiosk guide
    source: https://techcommunity.microsoft.com/blog/Windows-ITPro-blog/connect-to-cloud-pcs-from-windows-10-kiosks-using-windows-app/4274384
    source_party: first-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Windows App
      role: Executable name in Microsoft's Mac CLI documentation
      source: https://learn.microsoft.com/en-us/windows-app/cli-macos
      source_party: first-party
    paths:
    - value: /Applications/Windows App.app/Contents/MacOS/Windows App
      role: Default Mac executable path documented by Microsoft; verify local installation
      source: https://learn.microsoft.com/en-us/windows-app/cli-macos
      source_party: first-party
recent_research:
- title: Remote Desktop Client Information Disclosure Vulnerability (CVE-2026-108418)
  url: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-108418
  published_utc: '2026-11-10'
  scope_note: Microsoft lists Windows App Client for Windows Desktop below 2.0.1489.0 among affected products; the advisory also covers Windows operating systems.
---

# Windows App

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:windows_app:*:*:*:*:*:windows:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Windows%20App). Windows App Client for Windows Desktop. The CPE does not cover the macOS client or the older Remote Desktop client as an identical package. The entries below are a minimum set with explicit Windows App affected-product evidence; they are not a complete CPE query result.

## Application brief

[Windows App](https://learn.microsoft.com/en-us/windows-app/overview) is Microsoft's unified remote desktop client for Windows 365 Cloud PCs, Azure Virtual Desktop, Microsoft Dev Box, Remote Desktop Services, and connected PCs. The accessible resource set and sign-in method depend on platform and tenant configuration. This card identifies Windows Store product **9N1F85V9T8BN** and separately documents the native Mac client. It must not be collapsed with the old Remote Desktop client package or with the Windows 365 cloud service itself.

## Endpoint footprint

Microsoft's [Windows 10 kiosk deployment guide](https://techcommunity.microsoft.com/blog/Windows-ITPro-blog/connect-to-cloud-pcs-from-windows-10-kiosks-using-windows-app/4274384) gives `Windows365.exe` under `%ProgramFiles%\WindowsApps\MicrosoftCorporationII.Windows365_*8wekyb3d8bbwe\`. The generated hunt combines the process with the `MicrosoftCorporationII.Windows365_` package prefix; a standalone `Windows365.exe` filename is a weak identity. The older Win32 `msrdc.exe` client and Windows' built-in `mstsc.exe` are different package identities and are excluded from the primary selector.

For macOS, [Microsoft's CLI documentation](https://learn.microsoft.com/en-us/windows-app/cli-macos) explicitly identifies executable `Windows App` in `/Applications/Windows App.app/Contents/MacOS/`. The [Mac App Store item 1295203466](https://apps.apple.com/in/app/windows-app/id1295203466) names Microsoft Corporation as developer and identifies the current Mac client, previously called Microsoft Remote Desktop. The Mac App Store and Windows Store packages have different identities. Check code signature, bundle ID, and installed version on the Mac before attribution.

## Operating system support

[Microsoft's overview](https://learn.microsoft.com/en-us/windows-app/overview) covers Windows, macOS, iOS/iPadOS, Android, and web access with feature differences. This brief gives native Windows and macOS selectors, with Mac App Store item **1295203466** and Windows Store ID **9N1F85V9T8BN** treated separately. A Linux browser session to Windows 365 does not imply a native Linux Windows App process, and no Linux binary is claimed.

## Network telemetry

Connections can terminate at tenant-specific Azure Virtual Desktop feeds, gateways, Cloud PCs, Remote Desktop Services gateways, or direct PCs, with identity traffic to Microsoft Entra. No stable hostname that uniquely establishes this client was verified; a generic Microsoft login or `windows.cloud.microsoft` web visit could be browser activity. Correlate process-path events, authenticated sign-in, remote-session metadata, destination, and tenant resource assignment. Treat RDP traffic from other clients separately.

## Signing certificates

The Store and Mac App Store identify **Microsoft** as publisher; neither listing supplies a current leaf code-signing certificate fingerprint for these installed executables. Verify the AppX/MSIX package signature on Windows and the code-signing chain on macOS. A similarly named remote client or copied executable is not an official installation.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) give a **1975** founding in the **United States**. [Microsoft's Windows App overview](https://learn.microsoft.com/en-us/windows-app/overview) and the [Store listing](https://www.microsoft.com/en-us/p/windows-app/9n1f85v9t8bn) show the current Windows App naming and iconography. Procurement should distinguish the free client from separately licensed Windows 365, Azure Virtual Desktop, and Microsoft Dev Box services.

## Analyst notes

Confirm Store ID **9N1F85V9T8BN**, package family `MicrosoftCorporationII.Windows365_8wekyb3d8bbwe`, `Windows365.exe` path, package version, and signature. The Windows App client does not prove a successful remote session; session, identity, and destination telemetry are needed. The November 2026 advisories list client version **2.0.1489.0** as a threshold for several issues; applicability differs by CVE.

## TPRM intake considerations

**Potential risk.** The client can expose enterprise desktops, cloud resources, clipboard, local drives, printers, and credentials depending on policy. Vulnerable remote-session parsing and excessive gateway access can expand the impact of a compromised device or account.

**Questions and evidence to request.** Identify tenant and service owner, resource types, authentication/MFA, conditional access, device compliance, session recording and logs, clipboard/drive redirection, gateway rules, data residency, licensing, retention, incident response, and patch cadence for both Windows and Mac clients. Validate vulnerable versions against each advisory rather than treating every RDP CVE as a Windows App issue.

## CVEs published in the past six months

**Verified NVD product mentions: at least 8.** These CVEs were published from 2026-06-25 through 2026-12-25 UTC and mention this product explicitly; checked 2026-12-25T16:29:28Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-122273](https://nvd.nist.gov/vuln/detail/CVE-2026-122273) | 2026-12-08 | Use after free in Windows Remote Desktop allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-121678](https://nvd.nist.gov/vuln/detail/CVE-2026-121678) | 2026-11-10 | Out-of-bounds read in Remote Desktop Client allows an unauthorized attacker to disclose information over a network. | 5.3 (v3.1, MEDIUM) |
| [CVE-2026-121677](https://nvd.nist.gov/vuln/detail/CVE-2026-121677) | 2026-11-10 | Out-of-bounds read in Remote Desktop Client allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-119932](https://nvd.nist.gov/vuln/detail/CVE-2026-119932) | 2026-11-10 | Null pointer dereference in Windows Remote Desktop could allow network denial of service in Windows App Client for Windows Desktop before 2.0.1489.0. | 7.5 (v3.1, HIGH) |
| [CVE-2026-119390](https://nvd.nist.gov/vuln/detail/CVE-2026-119390) | 2026-11-10 | Heap-based buffer overflow in Remote Desktop Client could allow local code execution in Windows App Client for Windows Desktop before 2.0.1489.0. | 7.8 (v3.1, HIGH) |
| [CVE-2026-108419](https://nvd.nist.gov/vuln/detail/CVE-2026-108419) | 2026-11-10 | Out-of-bounds read in Remote Desktop Client allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-108418](https://nvd.nist.gov/vuln/detail/CVE-2026-108418) | 2026-11-10 | Out-of-bounds read in Remote Desktop Client could disclose information over a network in Windows App Client for Windows Desktop before 2.0.1489.0. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-108417](https://nvd.nist.gov/vuln/detail/CVE-2026-108417) | 2026-11-10 | Out-of-bounds read in Remote Desktop Client allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [Remote Desktop Client Information Disclosure Vulnerability (CVE-2026-108418)](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-108418) — Microsoft, 2026-11-10 (First party). Microsoft's advisory lists Windows App Client for Windows Desktop among affected products before 2.0.1489.0.

## Sources

- [Windows App overview](https://learn.microsoft.com/en-us/windows-app/overview) (First party)
- [Microsoft kiosk guide with exact Windows executable path](https://techcommunity.microsoft.com/blog/Windows-ITPro-blog/connect-to-cloud-pcs-from-windows-10-kiosks-using-windows-app/4274384) (First party)
- [Windows App macOS CLI and executable path](https://learn.microsoft.com/en-us/windows-app/cli-macos) (First party)
- [Mac App Store Windows App item 1295203466](https://apps.apple.com/in/app/windows-app/id1295203466) (Third party; exact Mac Store identity)
- [Windows App Store listing](https://www.microsoft.com/en-us/p/windows-app/9n1f85v9t8bn) (Third party; Store metadata)
- [NVD Windows App CPE detail](https://nvd.nist.gov/products/cpe/detail/62355d94-c87f-4b0f-88f9-4af7b521dda5) (Third party)
- [NVD CVE-2026-119390](https://nvd.nist.gov/vuln/detail/CVE-2026-119390) (Third party)
- [NVD CVE-2026-119932](https://nvd.nist.gov/vuln/detail/CVE-2026-119932) (Third party)
- [NVD CVE-2026-108418](https://nvd.nist.gov/vuln/detail/CVE-2026-108418) (Third party)
- [NVD CVE-2026-44799](https://nvd.nist.gov/vuln/detail/CVE-2026-44799) (Third party)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party)
