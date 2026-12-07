---
title: eduVPN client
slug: eduvpn-client
category: vpn
summary: Education and research VPN client that discovers participating institutions and establishes Institute Access or Secure Internet tunnels.
vendor: SURF B.V.
website: https://www.eduvpn.org/client-apps/
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1317704208 published by SURF B.V.; reviewed process and paths are from the eduVPN macOS client.
  source: https://apps.apple.com/us/app/eduvpn-client/id1317704208?mt=12
  source_party: third-party
- name: Windows
  scope: Separate official Windows client; no Windows executable or installation path was verified for this card.
  source: https://www.eduvpn.org/client-apps/
  source_party: first-party
- name: Linux
  scope: Separate official Linux client; no Linux package-specific process or image path was verified for this card.
  source: https://www.eduvpn.org/client-apps/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: disco.eduvpn.org
    role: Official eduVPN discovery service for server and organization lists; a DNS event alone does not prove client installation
    source: https://docs.eduvpn.org/server/v3/server-discovery.html
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: eduVPN
      role: Main macOS app executable documented in vendor firewall troubleshooting
      source: https://www.eduvpn.org/macos-firewall-intermittently-blocks-vpn-after-sleep/
      source_party: first-party
    paths:
    - value: /Applications/eduVPN.app/Contents/MacOS/eduVPN
      role: Main native app image documented by eduVPN support
      source: https://www.eduvpn.org/macos-firewall-intermittently-blocks-vpn-after-sleep/
      source_party: first-party
    - value: /Applications/eduVPN.app/Contents/PlugIns/TunnelExtension-macOS.appex
      role: VPN Network Extension bundle path; this is not a process image
      source: https://www.eduvpn.org/macos-firewall-intermittently-blocks-vpn-after-sleep/
      source_party: first-party
      detect: false
recent_research: []
---

# eduVPN client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=eduVPN%20client). No product-specific NVD CPE was established for the SURF macOS eduVPN client. eduVPN servers, underlying OpenVPN or WireGuard components, and mobile clients are distinct vulnerability scopes.

## Application brief

The [Mac App Store listing](https://apps.apple.com/us/app/eduvpn-client/id1317704208?mt=12) identifies a Mac-only Store item by developer **SURF B.V.** for the GÉANT research and education community. The client has two service modes: **Institute Access** reaches private campus resources, and **Secure Internet** uses a participant gateway when a user needs a VPN on an untrusted network. It discovers organizations, authenticates to the chosen institution, obtains a VPN profile, and runs a macOS Network Extension for the tunnel. The institution, gateway, route scope, and split-tunnel policy determine actual access, not the app icon alone. [Official client page](https://www.eduvpn.org/client-apps/) (first party); [server API](https://docs.eduvpn.org/server/v3/api.html) (first party).

## Operating system support

- **macOS:** Exact Store item `1317704208` with reviewed main app and Network Extension paths. [App Store](https://apps.apple.com/us/app/eduvpn-client/id1317704208?mt=12) (third party); [eduVPN macOS support](https://www.eduvpn.org/macos-firewall-intermittently-blocks-vpn-after-sleep/) (first party).
- **Windows:** Official separate desktop client; process and install path remain unverified for this card. [Official downloads](https://www.eduvpn.org/client-apps/) (first party).
- **Linux:** Official separate desktop client; process and install path remain unverified for this card. [Official downloads](https://www.eduvpn.org/client-apps/) (first party).

Android and iOS clients also exist but are outside this desktop chart identity. [Official downloads](https://www.eduvpn.org/client-apps/) (first party).

## Endpoint footprint

The [eduVPN support investigation](https://www.eduvpn.org/macos-firewall-intermittently-blocks-vpn-after-sleep/) gives the native executable `/Applications/eduVPN.app/Contents/MacOS/eduVPN` and the tunnel extension bundle `/Applications/eduVPN.app/Contents/PlugIns/TunnelExtension-macOS.appex`. The executable basename is `eduVPN`. The extension path is bundle context, not an executable image or independent proof that a tunnel is active. The same support article shows that macOS Application Firewall can interfere with the extension after sleep on managed devices using “Block all incoming connections.” Verify Network Extension state, assigned VPN routes, and endpoint policy to establish active connectivity. The app can be installed outside `/Applications`, so path-only hunts have expected false negatives.

## Network telemetry

The first-party [server discovery specification](https://docs.eduvpn.org/server/v3/server-discovery.html) names `https://disco.eduvpn.org/v2/server_list.json` and `organization_list.json`. After selection, the client contacts an **institution-specific** HTTPS host and its `/.well-known/vpn-user-portal` document to discover OAuth and API endpoints; tunnel transport then goes to the chosen gateway. [eduVPN API documentation](https://docs.eduvpn.org/server/v3/api.html) (first party). A request to the discovery host is a useful lead, but it is shared across platforms and can be produced by a browser. Correlate it with the native app and Network Extension; do not treat a DNS lookup as proof of VPN use.

## Signing certificates

The current Store build's macOS signing subject, Team ID, serial, and fingerprint were not independently verified. An [archived predecessor repository](https://github.com/eduvpn/macos) names a historical `Developer ID Application: SURFnet B.V. (ZYJ4TZX4UU)` workflow, but that repository was archived in 2020 and does not establish the current SURF B.V. Store signer. Check the installed app's code signature and Team ID locally before using signer as an allow or detection condition. The [Store developer field](https://apps.apple.com/us/app/eduvpn-client/id1317704208?mt=12) is publisher identity, not cryptographic validation.

## Company and iconography

eduVPN began as a SURF project in **2015**. The broader Dutch SURF organization dates to **1987**. The Store seller is **SURF B.V.**, the operating company whose current statutory name took effect in the **2020** legal merger; it is registered in **Utrecht, Netherlands**. Those dates refer to different entities, so 2020 should not be read as the founding year of SURF. The eduVPN shield/connection icon is useful to recognize the Store listing, but App Store item ID `1317704208` and the installed package signature are stronger identity checks. [Project history](https://www.eduvpn.org/about-eduvpn/) (first party); [SURF history](https://www.surf.nl/en/about/the-history-of-surf) (first party); [SURF corporate details](https://www.surf.nl/en/about/contact-with-surf) (first party); [Store icon and seller](https://apps.apple.com/us/app/eduvpn-client/id1317704208?mt=12) (third party).

## Analyst notes

The generated Mac process and path hunts cover the reviewed native app; the Network Extension bundle is context only. A process launch or `disco.eduvpn.org` request cannot establish which institution was chosen or whether a tunnel reached an active state. Use Network Extension logs, VPN profile, routes, and the selected gateway to determine actual connectivity. Keep Windows and Linux clients separate until their package-specific images are verified.

## TPRM intake considerations

**Potential risk.** A VPN client can route corporate traffic through an institutional gateway, alter DNS resolution, and create access into private networks. Review whether users may select arbitrary organizations or Secure Internet gateways, how credentials and profile tokens are stored, and whether security inspection, conditional access, and split-tunnel policy still apply.

**Evidence to request.** Record the sponsoring institution and business owner, approved use mode, server operator, identity provider, data classification, tunnel protocols, route/DNS policy, gateway jurisdiction, logging and retention commitments, incident contact, update owner, client version, and offboarding steps. Confirm that managed Mac firewall policy allows the documented Network Extension without broad exclusions.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T23:04:51Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware story was verified for this exact macOS Store client. The [October 2025 macOS firewall investigation](https://www.eduvpn.org/macos-firewall-intermittently-blocks-vpn-after-sleep/) is older operational research and appears in endpoint and intake notes rather than the date-filtered threat feed.

## Sources

- [Exact Mac App Store item 1317704208](https://apps.apple.com/us/app/eduvpn-client/id1317704208?mt=12) (third party)
- [Official eduVPN client downloads and service modes](https://www.eduvpn.org/client-apps/) (first party)
- [First-party macOS app and Network Extension paths](https://www.eduvpn.org/macos-firewall-intermittently-blocks-vpn-after-sleep/) (first party)
- [First-party discovery endpoints](https://docs.eduvpn.org/server/v3/server-discovery.html) (first party)
- [First-party API and institution endpoint flow](https://docs.eduvpn.org/server/v3/api.html) (first party)
- [SURF corporate legal identity](https://www.surf.nl/en/about/contact-with-surf) (first party)
- [History of SURF organization](https://www.surf.nl/en/about/the-history-of-surf) (first party)
- [eduVPN project history](https://www.eduvpn.org/about-eduvpn/) (first party)
- [NVD eduVPN client CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=eduVPN%20client) (third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (first party)
