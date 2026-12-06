---
title: Proton VPN
slug: proton-vpn
category: vpn
summary: VPN client that establishes encrypted tunnels and manages server, protocol, and kill-switch
  settings.
vendor: Proton AG
website: https://protonvpn.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:17:58Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://protonvpn.com/support/download-protonvpn
  source_party: first-party
- name: macOS
  scope: Current macOS app supports version 14 or later; older app releases exist for
    macOS 11 through 13 but are outside the current release channel.
  source: https://protonvpn.com/support/protonvpn-mac-vpn-application
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.protonvpn.www
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ProtonVPN
      role: Native Mac GUI executable observed in a 2022 technical analysis;
        context only until the current binary image is verified
      source: https://markuta.com/protonvpn-macos-certificate-pinning-bypass/
      source_party: third-party
      detect: false
    - value: ch.protonvpn.mac.WireGuard-Extension
      role: WireGuard Network Extension process observed by a user on 2026 Mac
        builds; present only when the corresponding tunnel component runs
      source: https://github.com/ProtonVPN/ios-mac-app/issues/35
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/ProtonVPN.app
      role: Current Homebrew cask application bundle for the Proton macOS app;
        context only because users can install it elsewhere
      source: https://formulae.brew.sh/cask/protonvpn
      source_party: third-party
      detect: false
    - value: /Applications/ProtonVPN.app/Contents/MacOS/ProtonVPN
      role: Native GUI image path observed in a 2022 analysis; historical context
        only pending current package verification
      source: https://markuta.com/protonvpn-macos-certificate-pinning-bypass/
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: protonvpn-app
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.protonvpn.www/blob/master/com.protonvpn.www.yml
      source_party: third-party
      command_line_marker: /app/bin/protonvpn-app
    - value: nm-protun-service
      role: Compiled Proton tunnel helper installed by reviewed Flatpak
      source: https://github.com/flathub/com.protonvpn.www/blob/master/com.protonvpn.www.yml
      source_party: third-party
    paths:
    - value: /app/bin/protonvpn-app
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.protonvpn.www/blob/master/com.protonvpn.www.yml
      source_party: third-party
    - value: /app/libexec/nm-protun-service
      role: Compiled Proton tunnel helper image
      source: https://github.com/flathub/com.protonvpn.www/blob/master/com.protonvpn.www.yml
      source_party: third-party
    - value: ~/.var/app/com.protonvpn.www/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Proton VPN

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:proton:protonvpn:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ProtonVPN). NVD maps the ProtonVPN product family; compare affected versions and the installed Linux GUI build. Legacy vendor spellings were not merged into this family.

## Application brief

The Linux GUI authenticates a Proton account, selects VPN servers, configures NetworkManager, and starts tunnel components. The reviewed Flatpak installs a Python protonvpn-app entry point and a compiled nm-protun-service helper; GUI presence and an active VPN tunnel are separate observations. NetworkManager state and routes are stronger evidence of use than a domain lookup. [Official product](https://protonvpn.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.protonvpn.www) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://protonvpn.com/support/download-protonvpn) (first-party).
- **macOS:** Current app supports macOS 14 or later; older releases exist for macOS 11 through 13. [Source](https://protonvpn.com/support/protonvpn-mac-vpn-application) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.protonvpn.www) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.protonvpn.www/blob/master/com.protonvpn.www.yml) declares `protonvpn-app` as its launch command. The Linux process inventory includes `protonvpn-app`, with executable path `/app/bin/protonvpn-app`. The manifest also installs the compiled `nm-protun-service` helper at `/app/libexec/nm-protun-service`. The Flatpak per-app data and configuration root is `~/.var/app/com.protonvpn.www/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

For macOS, the [vendor's current guide](https://protonvpn.com/support/protonvpn-mac-vpn-application) confirms a separate native app, and the [Homebrew cask](https://formulae.brew.sh/cask/protonvpn) currently records the `ProtonVPN.app` bundle. A [2022 technical analysis](https://markuta.com/protonvpn-macos-certificate-pinning-bypass/) observed the GUI executable at `/Applications/ProtonVPN.app/Contents/MacOS/ProtonVPN`; a [2026 issue in Proton's official repository](https://github.com/ProtonVPN/ios-mac-app/issues/35) observed the `ch.protonvpn.mac.WireGuard-Extension` process on active tunnels. These image observations are third-party context, not verified current package paths. An installed GUI or extension does not by itself prove that a VPN tunnel is active.

## Network telemetry

Authentication and server selection contact Proton control services; tunnel endpoints depend on the selected server and protocol. A VPN connection can redirect DNS and application traffic, reducing visibility at the endpoint or network perimeter. Correlate the client and helper processes with NetworkManager VPN profiles, interface creation, and destination IP.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Proton AG** [on the package listing](https://flathub.org/apps/com.protonvpn.www) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Proton says it began in Switzerland in 2014. Proton VPN is operated by Proton AG and uses the Proton brand. The Flathub icon is package metadata, not proof of a signed binary. [History source](https://protonvpn.com/about) (First Party). [Flathub package and icon](https://flathub.org/apps/com.protonvpn.www) (Third party).

## Analyst notes

The Flatpak command protonvpn-app is a Python entry point and may appear under an interpreter in process telemetry. The generated path and process hunts include its launcher command line; the separately compiled nm-protun-service helper is also installed by the manifest. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Determine whether personal VPN use is permitted, who owns the account, what traffic is tunneled, whether split tunneling or kill switch is enabled, and how security monitoring remains available. Review jurisdiction, logging claims, audit reports, update source, and incident contact.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T19:33:50Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Proton VPN Flathub package and icon](https://flathub.org/apps/com.protonvpn.www) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.protonvpn.www/blob/master/com.protonvpn.www.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.protonvpn.www/blob/master/com.protonvpn.www.yml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://protonvpn.com/support/download-protonvpn) (First party)
- [Publisher or project history](https://protonvpn.com/about) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ProtonVPN) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
