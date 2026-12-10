---
title: Mixed Reality Link
slug: mixed-reality-link
category: utilities
summary: Microsoft Windows 11 client for pairing a Meta Quest headset and streaming virtual desktop displays, audio, and camera input.
vendor: Microsoft Corporation
website: https://blogs.windows.com/windowsexperience/2025/10/30/immersive-productivity-with-windows-and-meta-quest-now-generally-available/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store product 9PCNZPD0ZW44 on Windows 11; Meta Quest's companion Windows App is a separate headset-side product.
  source: https://www.microsoft.com/en-us/p/mixed-reality-link/9pcnzpd0zw44
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: MixedRealityLink.exe
    role: Store package foreground/device-discovery executable in crash report
    source: https://github.com/Raphire/Win11Debloat/issues/210
    source_party: third-party
  - value: MixedRealityLinkSvc.exe
    role: Mixed Reality Link Windows service under the same Store package family
    source: https://forum.viry.cz/viewtopic.php?p=1561443
    source_party: third-party
  - value: MrBackgroundHost.exe
    role: Package background host with observed Windows Firewall allow rules
    source: https://forum.viry.cz/viewtopic.php?p=1561443
    source_party: third-party
  - value: MixedRealityPairingHelper.exe
    role: Package pairing helper process in endpoint diagnostic
    source: https://forum.viry.cz/viewtopic.php?p=1561443
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.MixedRealityLink_
    role: Versioned Store package root prefix; verify 8wekyb3d8bbwe family suffix
    source: https://forum.viry.cz/viewtopic.php?p=1561443
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Mixed Reality Link

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mixed+Reality+Link). NVD returned no exact Mixed Reality Link CPE on 2026-12-10; former Windows Mixed Reality platform and headset components are distinct.

## Application brief

Mixed Reality Link is Microsoft's Windows PC client for pairing with a Meta Quest 3 or 3S headset and displaying a local Windows desktop on multiple virtual monitors. The headset runs a separate Windows App companion; the PC package is Microsoft Store product [9PCNZPD0ZW44](https://www.microsoft.com/en-us/p/mixed-reality-link/9pcnzpd0zw44). Microsoft announced general availability in October 2025 after a preview, and the linked headset can display local Windows 11 or Windows 365 sessions. [Microsoft product announcement](https://blogs.windows.com/windowsexperience/2025/10/30/immersive-productivity-with-windows-and-meta-quest-now-generally-available/) (first party). The September 2026 [release](https://techcommunity.microsoft.com/blog/mixed-reality-link/microphone-and-camera-streaming-for-mixed-reality-link/4558081) added headset microphone, passthrough camera, and avatar camera sources from version 26.9105.9070.0; installed build matters for those capabilities.

## Operating system support

Microsoft describes Mixed Reality Link as a [Windows 11 PC installation](https://blogs.windows.com/windowsexperience/2025/10/30/immersive-productivity-with-windows-and-meta-quest-now-generally-available/). The Meta Quest headset runs a distinct Windows App companion and is not a Windows, macOS, or Linux installation of this PC executable. No Mac or Linux build of the reviewed Store product was established.

## Endpoint footprint

The exact Store package family observed in independent endpoint reports is `Microsoft.MixedRealityLink_*__8wekyb3d8bbwe` beneath `C:\Program Files\WindowsApps\`. A [crash report](https://github.com/Raphire/Win11Debloat/issues/210) names `DeviceDiscovery\MixedRealityLink.exe`. A separate [2026 endpoint diagnostic](https://forum.viry.cz/viewtopic.php?p=1561443) shows `Platform\MixedRealityLinkSvc.exe` as the `MixedRealityLinkSvc` Windows service, `Platform\MixedRealityPairingHelper.exe` as a process, and firewall rules for `Platform\MrBackgroundHost.exe`. These are concrete filenames inside versioned packages; the catalog detects the package-root prefix and checks the full family, signer, and version on an endpoint. Service installation, foreground launch, pairing, and active desktop streaming are different states.

## Network telemetry

Microsoft's [data-handling disclosure](https://learn.microsoft.com/en-us/legal/mixed-reality/mixed-reality-link-data-handling) says pairing shares the PC display name, unique PC identifier, and IP address with the headset/operator, including via QR code, and that optional diagnostic data has separate opt-in controls. The observed [Windows Firewall rules](https://forum.viry.cz/viewtopic.php?p=1561443) allow `MrBackgroundHost.exe`; this supports a network-capable component but does not establish a stable remote host, protocol, port, or exfiltration. Correlate local headset pairing, service and background-host process paths, firewall/network events, and user context. Microsoft, Meta, and Windows 365 destinations are shared across products and not app-exclusive indicators.

## Signing certificates

An independent [endpoint diagnostic](https://forum.viry.cz/viewtopic.php?p=1561443) attributes `MixedRealityLinkSvc.exe` and `MrBackgroundHost.exe` in the exact Store package to signer **Microsoft Corporation**. No leaf certificate fingerprint or version-wide signature chain was independently verified. Validate the installed package signature and publisher family suffix before using signer identity to allow or suppress these binaries.

## Company and iconography

Microsoft Corporation, the US software company founded in 1975, publishes this Store product. The [Store identity](https://www.microsoft.com/en-us/p/mixed-reality-link/9pcnzpd0zw44) supplies the current Mixed Reality Link icon; Microsoft [product pages](https://blogs.windows.com/windowsexperience/2025/10/30/immersive-productivity-with-windows-and-meta-quest-now-generally-available/) show the virtual-monitor and Meta Quest workflow. This app is distinct from the discontinued Windows Mixed Reality platform, despite the overlapping name.

## Analyst notes

The Windows Store package prefix and four executables are stronger presence leads than the generic words “mixed reality.” The guarded detections should resolve the complete package root, Microsoft signer, and on-disk build. A present service or firewall rule does not prove headset pairing or camera use. Conversely, a paired headset may connect over a local network without an easily unique Internet domain. Some older reports reflect version 25.x, while the documented microphone/camera feature requires 26.9105.9070.0 or later.

## TPRM intake considerations

**Potential risk.** The product transmits desktop display content to a third-party headset and exchanges PC name, ID, and IP address for pairing. A compromised or unmanaged headset could expose confidential screens. Newer builds can present headset microphone and camera streams to Windows apps; these inputs and the headset operator's own privacy terms require separate review. Optional diagnostics and Windows 365 use add data-processing considerations.

**Questions and evidence to request.** Identify approved headset models and ownership, display/data classifications, pairing and unlinking procedure, local-network trust, remote or Windows 365 use, camera/microphone permissions, Meta account and privacy terms, diagnostics opt-in, Store update policy, security contact, logging, and offboarding. Confirm the deployed version before assuming microphone/camera capability.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:36:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat-intelligence, security, or malware research was verified as specifically assessing this Mixed Reality Link Store product. Product release and support discussions are used for capability and deployment context, not labeled as threat findings.

## Sources

- [Microsoft product and platform announcement](https://blogs.windows.com/windowsexperience/2025/10/30/immersive-productivity-with-windows-and-meta-quest-now-generally-available/) (First party)
- [Exact Store product identity](https://www.microsoft.com/en-us/p/mixed-reality-link/9pcnzpd0zw44) (First party)
- [Microsoft data-handling and diagnostic controls](https://learn.microsoft.com/en-us/legal/mixed-reality/mixed-reality-link-data-handling) (First party)
- [Microsoft microphone and camera release scope](https://techcommunity.microsoft.com/blog/mixed-reality-link/microphone-and-camera-streaming-for-mixed-reality-link/4558081) (First party)
- [Product-scoped foreground executable crash report](https://github.com/Raphire/Win11Debloat/issues/210) (Third party)
- [Product-scoped service, helper, background host, signer and firewall report](https://forum.viry.cz/viewtopic.php?p=1561443) (Third party)
- [NVD exact-product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mixed+Reality+Link) (Third party)
