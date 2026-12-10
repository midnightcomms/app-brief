---
title: Azure VPN Client
slug: azure-vpn-client
category: vpn
summary: Microsoft point-to-site VPN client for Azure VPN Gateway and Virtual WAN, with Entra ID and certificate authentication.
vendor: Microsoft Corporation
website: https://learn.microsoft.com/azure/vpn-gateway/point-to-site-entra-vpn-client
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Windows 11 x64, x86, and ARM64; Microsoft Store product 9NP355QT2SQB and Microsoft.AzureVpn MSIX family. Direct-download and WinGet channels can release at different times.
  source: https://learn.microsoft.com/en-us/azure/vpn-gateway/azure-vpn-client-versions
  source_party: first-party
- name: macOS
  scope: Mac App Store product 1553936137, macOS 13 or later; the observed tunnel-extension path is from a 2024 installation, so verify its layout in a current package.
  source: https://apps.apple.com/us/app/azure-vpn-client/id1553936137?mt=12
  source_party: first-party
indicators:
  binaries:
  - value: AzVpnAppx.exe
    role: Packaged Windows client UI process in Microsoft AzureVpn package
    source: https://devblogs.microsoft.com/insidemsix/how-to-tell-if-a-process-is-packaged/
    source_party: first-party
  - value: AzVpnSysTrayApp.exe
    role: Packaged Windows system-tray process in Microsoft AzureVpn package
    source: https://devblogs.microsoft.com/insidemsix/find-msix-package-application-identity/
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.AzureVpn_
    role: Version-independent Windows MSIX package prefix observed with Azure VPN Client processes
    source: https://devblogs.microsoft.com/insidemsix/find-msix-package-application-identity/
    source_party: first-party
  - value: C:\Users\%USERNAME%\AppData\Local\Packages\Microsoft.AzureVpn_8wekyb3d8bbwe\LocalState\LogFiles
    role: Per-user Azure VPN Client logs; context for investigation, not executable presence
    source: https://learn.microsoft.com/en-us/answers/questions/5875569/azure-vpn-black-window?page=1
    source_party: third-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: MacTunnelExtension
      role: Azure VPN Client packet-tunnel extension observed in an installed Mac application bundle in 2024
      source: https://learn.microsoft.com/en-us/answers/questions/1836501/azure-vpnclient-on-mac-cant-connect-anymore
      source_party: third-party
    paths:
    - value: /Applications/Azure VPN Client.app/Contents/PlugIns/MacTunnelExtension.appex/Contents/MacOS/MacTunnelExtension
      role: Observed macOS network extension executable path; confirm current bundle ID and version
      source: https://learn.microsoft.com/en-us/answers/questions/1836501/azure-vpnclient-on-mac-cant-connect-anymore
      source_party: third-party
    - value: /Applications/Azure VPN Client.app
      role: Mac App Store application bundle containing the tunnel extension
      source: https://learn.microsoft.com/en-us/answers/questions/1836501/azure-vpnclient-on-mac-cant-connect-anymore
      source_party: third-party
recent_research: []
windows_process_path_guard: true
---

# Azure VPN Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Azure%20VPN%20Client). NVD exact Azure VPN Client and Microsoft Azure VPN Client CPE searches returned zero records on 2026-12-10. Gateway and unrelated Azure products are excluded.

## Application brief

[Azure VPN Client](https://learn.microsoft.com/azure/vpn-gateway/point-to-site-entra-vpn-client) is Microsoft's endpoint client for point-to-site connections to Azure VPN Gateway and Azure Virtual WAN. Administrators distribute a gateway-generated profile, and the client can authenticate through Microsoft Entra ID or certificates. The profile sets gateway address, audience, routes, DNS, tunnel behavior, and trust settings. The ranked Windows Store product is **9NP355QT2SQB**; [Microsoft's version guide](https://learn.microsoft.com/en-us/azure/vpn-gateway/azure-vpn-client-versions) notes that Store, WinGet, and downloadable MSIX builds can be released at different times.

## Operating system support

The current [Windows version guide](https://learn.microsoft.com/en-us/azure/vpn-gateway/azure-vpn-client-versions) supports Windows 11 on x64, x86, and ARM64. The [Mac App Store listing](https://apps.apple.com/us/app/azure-vpn-client/id1553936137?mt=12) supports macOS 13 or later. Microsoft [retired the Linux preview on 2026-08-31](https://learn.microsoft.com/azure/vpn-gateway/point-to-site-entra-vpn-client), so Linux is historical context rather than a currently supported client OS in this brief.

## Endpoint footprint

A [Microsoft MSIX engineering post](https://devblogs.microsoft.com/insidemsix/how-to-tell-if-a-process-is-packaged/) identifies `AzVpnAppx.exe` and `AzVpnSysTrayApp.exe` as packaged Azure VPN Client processes. A [follow-up package-identity example](https://devblogs.microsoft.com/insidemsix/find-msix-package-application-identity/) records `Microsoft.AzureVpn_4.0.5.0_x64__8wekyb3d8bbwe`. Use the `C:\Program Files\WindowsApps\Microsoft.AzureVpn_` package prefix with these process names; the version and architecture segment vary. A [May 2026 user diagnostic](https://learn.microsoft.com/en-us/answers/questions/5875569/azure-vpn-black-window?page=1) also shows `AzVpnAppx.exe` running and logs in `%LOCALAPPDATA%\Packages\Microsoft.AzureVpn_8wekyb3d8bbwe\LocalState\LogFiles`.

On macOS, a [Microsoft Q&A installation report](https://learn.microsoft.com/en-us/answers/questions/1836501/azure-vpnclient-on-mac-cant-connect-anymore) records `MacTunnelExtension` under `/Applications/Azure VPN Client.app/Contents/PlugIns/MacTunnelExtension.appex/Contents/MacOS/`. The report is from 2024 and establishes a historical product-specific path, not the current Mac Store signature or all versions. Confirm bundle ID `com.microsoft.AzureVpnMac`, installed version, and receipt before attributing a current Mac hit.

## Network telemetry

Tunnel destinations are tenant and gateway specific. The [configuration guide](https://learn.microsoft.com/azure/vpn-gateway/point-to-site-entra-vpn-client) documents Microsoft Entra sign-in via `login.microsoftonline.com` and imported gateway profiles, but that host is shared by many Microsoft applications. A VPN connection can change routes and DNS settings, including split or forced tunneling. Correlate the process and package identity with the imported profile, gateway hostname/IP, tunnel establishment, user identity, and routing changes; no generic Microsoft hostname is published as a product-exclusive presence indicator.

## Signing certificates

**Microsoft Corporation** is the publisher named for both the [Mac App Store client](https://apps.apple.com/us/app/azure-vpn-client/id1553936137?mt=12) and [Windows distribution](https://www.microsoft.com/en-us/download/details.aspx?id=108598). A current product-scoped leaf certificate subject, serial, and fingerprint were not independently verified. Treat the publisher as an identity lead and inspect the installed MSIX publisher/signature or macOS code signature and Team ID before applying a signer rule.

## Company and iconography

[Microsoft](https://news.microsoft.com/facts-about-microsoft/) was founded in **1975** in the **United States**. The [Windows listing](https://www.microsoft.com/en-us/p/azure-vpn-client/9np355qt2sqb) and [Mac listing](https://apps.apple.com/us/app/azure-vpn-client/id1553936137?mt=12) show the current product name and Azure-branded icon; the icon is only a visual aid and cannot authenticate a binary. Confirm product ID, package identity, and signature.

## Analyst notes

The Windows and macOS binaries above describe the same Azure VPN Client product, with OS-specific package layouts. A process or path hit is a presence lead, not proof of a connected tunnel or approved access. The Mac extension's older observation should be rechecked against the installed release. Do not merge Azure VPN Gateway service vulnerabilities into this endpoint client without affected-product evidence.

## TPRM intake considerations

**Potential risk.** A VPN client can extend remote network access to internal resources, change DNS and routes, and handle identity tokens and client certificates. Microsoft's [October 2026 release notes](https://learn.microsoft.com/en-us/azure/vpn-gateway/azure-vpn-client-versions) describe an option to disable certificate pinning from a profile; governance should define when that setting is allowed. Device single sign-on and always-on connection settings can also change authentication and session behavior.

**Questions and evidence to request.** Record the tenant, gateway, profile owner, approved authentication mode, certificate issuance and rotation, MFA and Conditional Access policy, split versus forced tunnel routes, DNS treatment, certificate-pinning policy, logging/retention, Mac extension approval, deployment channel, version inventory, update cadence, and offboarding steps. Verify whether the profile contains credentials or secrets before distributing it.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:36:35Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month report was verified as describing malware, exploitation, or an incident specific to the Azure VPN Client binary. Azure VPN Gateway service advisories and general Entra ID attacks are separate scopes and are not attributed to this endpoint app.

## Sources

- [Microsoft Azure VPN Client configuration](https://learn.microsoft.com/azure/vpn-gateway/point-to-site-entra-vpn-client) (First party; product capabilities, profile, Entra authentication, supported OS, Linux retirement; reviewed 2026-12-10 UTC)
- [Microsoft Azure VPN Client versions](https://learn.microsoft.com/en-us/azure/vpn-gateway/azure-vpn-client-versions) (First party; supported Windows releases, release channels, certificate-pinning option; reviewed 2026-12-10 UTC)
- [Microsoft MSIX packaged-process example](https://devblogs.microsoft.com/insidemsix/how-to-tell-if-a-process-is-packaged/) (First party; Windows process names; reviewed 2026-12-10 UTC)
- [Microsoft MSIX package-identity example](https://devblogs.microsoft.com/insidemsix/find-msix-package-application-identity/) (First party; Windows package family; reviewed 2026-12-10 UTC)
- [Mac App Store Azure VPN Client](https://apps.apple.com/us/app/azure-vpn-client/id1553936137?mt=12) (First party distribution listing; macOS identity, publisher, OS; reviewed 2026-12-10 UTC)
- [Mac tunnel extension report](https://learn.microsoft.com/en-us/answers/questions/1836501/azure-vpnclient-on-mac-cant-connect-anymore) (Third party user observation; historical Mac process/path, reviewed 2026-12-10 UTC)
- [NVD exact CPE query](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Azure%20VPN%20Client) (Third party; zero exact-name matches, reviewed 2026-12-10 UTC)
- [NVD exact CVE query](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=Azure%20VPN%20Client) (Third party; zero exact-name matches, reviewed 2026-12-10 UTC)
