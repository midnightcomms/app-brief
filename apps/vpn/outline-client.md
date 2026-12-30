---
title: Outline Client
slug: outline-client
category: vpn
summary: Client for connecting to independently operated Outline or compatible Shadowsocks servers with an access key.
vendor: Outline Foundation
website: https://getoutline.org/
updated: '2026-12-30'
updated_utc: '2026-12-30T00:00:54Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1356178125 is mac-software bundle org.outline.macos.client. The documented app executable path is a historical 2018 observation and needs current-version validation.
  source: https://itunes.apple.com/lookup?id=1356178125&country=us
  source_party: third-party
- name: Windows
  scope: Separate official Outline Client release; this brief does not assert a Windows executable or installation folder.
  source: https://github.com/OutlineFoundation/outline-apps
  source_party: first-party
- name: Linux
  scope: Separate official Outline Client release; this brief does not assert a Linux package-specific process or path.
  source: https://github.com/OutlineFoundation/outline-apps
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Outline
      role: Main Mac App Store Outline Client executable observed in the vendor's issue tracker
      source: https://github.com/OutlineFoundation/outline-apps/issues/100
      source_party: third-party
      image_path_guard: /Applications/Outline.app/Contents/MacOS/Outline
    paths:
    - value: /Applications/Outline.app/Contents/MacOS/Outline
      role: Mac App Store client's historical full image path, paired with the same org.outline.macos.client container as the current Store bundle ID
      source: https://github.com/OutlineFoundation/outline-apps/issues/100
      source_party: third-party
      detect: false
recent_research:
- title: 'What Is Outline VPN? How It Works and Is It Safe?'
  url: https://windscribe.com/blog/what-is-outline-vpn/
  published_utc: '2026-11-24'
  scope_note: Third-party security analysis of Outline's access-key and server-operator trust model; not a finding that the Mac client is compromised.
---

# Outline Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Outline%20VPN). Live NVD keyword search returned no exact Outline Client CPE on 2026-12-29; do not mix Client, Manager, server, and Shadowsocks scopes.

## Application brief

[Outline Client](https://getoutline.org/) accepts an access key and connects a device to an Outline server or compatible Shadowsocks server. The client is distinct from **Outline Manager**, which creates and administers servers; the [first-party repository](https://github.com/OutlineFoundation/outline-apps) contains both applications. The server operator controls the server and distributes keys, so an installed Client does not show who runs its tunnel or whether one is currently active.

The ranked Apple item `1356178125` is [Outline-Secure internet access](https://apps.apple.com/us/app/outline-secure-internet-access/id1356178125), published by **Outline Foundation**. Apple's live lookup classifies it as `mac-software` with bundle ID `org.outline.macos.client`. This is the Mac client, not a same-named game, Windows installer, or Outline Manager.

## Operating system support

The [first-party source repository](https://github.com/OutlineFoundation/outline-apps) describes Client support for **macOS, Windows, and Linux**, as well as mobile platforms. This brief's installed process and path evidence concerns the **Mac App Store** application only. Different platforms and package managers can use other binary names, drivers, extensions, and install locations. The App Store item is a desktop Mac record, not an iOS rank being projected onto macOS.

## Endpoint footprint

A [Mac App Store user and maintainer investigation](https://github.com/OutlineFoundation/outline-apps/issues/100) records `/Applications/Outline.app/Contents/MacOS/Outline` and the sandbox container `~/Library/Containers/org.outline.macos.client/`. The container string matches the live Apple lookup bundle ID for the ranked item. The executable basename is `Outline`, so a hunt should pair it with the full app path and corroborate the bundle ID. The path was observed in an older release; verify it on current version 1.23.0 and check the app's signing Team ID before treating a hit as the current Store build.

The same product may install a macOS VPN Network Extension. An [issue report from a newer Mac App Store release](https://github.com/OutlineFoundation/outline-apps/issues/2709) discusses a `VpnExtension.appex` bundle under `/Applications/Outline.app/Contents/PlugIns/`; that bundle's existence does not prove an active tunnel. Investigate macOS Network Extension state and routes when assessing actual use.

## Network telemetry

The [vendor FAQ](https://getoutline.org/faq/) says an access key is issued by an Outline Manager user and identifies the selected server. The client then connects to that operator-selected server, so there is no universal vendor hostname for tunnel traffic. A [November 2026 security analysis](https://windscribe.com/blog/what-is-outline-vpn/) explains that the key carries or resolves server details and that server trust is central to risk. Network telemetry should be correlated with the guarded Mac process, access-key provenance, VPN extension state, destination IP and port, routes, and DNS behavior. A Shadowsocks-like connection alone does not identify this client.

## Signing certificates

Apple identifies **Outline Foundation** as the current developer, but an App Store publisher field is not the app's leaf signing certificate, Team ID, or certificate fingerprint. No current installed package signature was independently observed. Confirm the app's code-signing identity and `org.outline.macos.client` bundle ID before using signer allowlisting or declaring a third-party copy trusted.

## Company and iconography

The [vendor FAQ](https://getoutline.org/faq/) says **Jigsaw launched Outline in 2018** and ownership transitioned in **2026** to the independent nonprofit **Outline Foundation**. The reviewed first-party source does not establish the Foundation's jurisdiction, so the product's historical Google/Jigsaw origin should not be presented as the Foundation's country of incorporation. The vendor site and Store page use Outline branding; the artwork can help distinguish Client from Manager in an inventory review but is not authentication evidence.

## Analyst notes

An Outline Client installation is an egress and VPN-policy lead. Determine whether the tunnel was connected, who supplied the key, what server was contacted, what traffic routes were changed, and whether the server is managed by the organization. Shared or publicly circulated access keys can expose traffic to an unknown operator. Keep the historic Mac image-path observation and current App Store bundle identity separate when assessing confidence.

## TPRM intake considerations

**Potential risk.** An independently operated proxy can route organization traffic outside approved controls. Access keys act as transferable bearer credentials, and the server operator controls the egress endpoint and can see metadata or traffic not separately protected end to end. The Client and server may have different operators and data-handling terms.

**Questions and evidence to request.** Identify server ownership, hosting jurisdiction, key issuance and rotation, route and DNS policy, split tunneling, logging at the server and cloud provider, permitted users, approval for remote egress, incident response, client update channel and package signing, independent security review, and key/device revocation during offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:58:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [What Is Outline VPN? How It Works and Is It Safe?](https://windscribe.com/blog/what-is-outline-vpn/) — 2026-11-24 UTC. Third-party security analysis of the Outline trust model, access keys, and server operators; it does not report compromise of the Mac App Store client.

## Sources

- [Apple lookup item 1356178125](https://itunes.apple.com/lookup?id=1356178125&country=us) (Third party; exact Mac app, publisher, bundle ID and mac-software classification; reviewed 2026-12-29 UTC)
- [Outline Apps repository](https://github.com/OutlineFoundation/outline-apps) (First party; Client versus Manager and supported platforms; reviewed 2026-12-29 UTC)
- [Outline Mac App Store issue 100](https://github.com/OutlineFoundation/outline-apps/issues/100) (Third-party installed-host observation in first-party tracker; Mac executable and container path; reviewed 2026-12-29 UTC)
- [Outline Mac App Store issue 2709](https://github.com/OutlineFoundation/outline-apps/issues/2709) (Third-party installed-host report; later extension bundle; reviewed 2026-12-29 UTC)
- [Outline FAQ](https://getoutline.org/faq/) (First party; product history and access-key trust; reviewed 2026-12-29 UTC)
- [Windscribe Outline security analysis](https://windscribe.com/blog/what-is-outline-vpn/) (Third party; access-key and server-operator risk; reviewed 2026-12-29 UTC)
