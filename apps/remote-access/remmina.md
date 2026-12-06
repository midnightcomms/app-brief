---
title: Remmina
slug: remmina
category: remote-access
summary: Linux remote desktop client for RDP, VNC, SSH, SPICE and other protocols.
vendor: Remmina community
website: https://www.remmina.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:12:59Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.remmina.Remmina
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: remmina
      role: Reviewed Flathub launch process
      source: https://gitlab.com/Remmina/Remmina/-/blob/v1.4.44/src/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/remmina
      role: Reviewed Flathub launch executable image
      source: https://gitlab.com/Remmina/Remmina/-/blob/v1.4.44/src/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/org.remmina.Remmina/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'WinPR PNG writer: heap out-of-bounds read leaks process heap into the produced PNG (16bpp
    CF_DIB clipboard sources)'
  url: https://github.com/FreeRDP/FreeRDP/security/advisories/GHSA-4g67-jhpc-q5xp
  published_utc: '2026-11-09'
  scope_note: First-party FreeRDP dependency advisory, not a Remmina product CVE. It concerns
    clipboard image conversion in FreeRDP before 3.33.0; the reviewed Remmina Flatpak manifest
    pins bundled FreeRDP 3.33.1.
---

# Remmina

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Remmina). No exact current NVD CPE was returned for the reviewed Remmina product search; similar names and dependencies are excluded.

## Application brief

Remmina is a GTK remote-access client that manages connection profiles and opens outbound sessions through protocol plugins. The reviewed org.remmina.Remmina Flatpak pins upstream Remmina v1.4.44 and builds FreeRDP 3.33.1 for RDP, alongside VNC, SSH, SPICE and other dependencies. The first-party CMake source compiles the native remmina target and installs it into the bindir, yielding /app/bin/remmina. Remmina itself is a client; an RDP or VNC connection from this process is not evidence of a Remmina server. The Flatpak grants network, full home filesystem, device access, audio, printing, smartcard and SSH-agent sockets. [Official product](https://www.remmina.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.remmina.Remmina) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.remmina.Remmina) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.remmina.Remmina/blob/master/org.remmina.Remmina.json) declares `remmina` as its launch command. The Linux process inventory includes `remmina`, with executable path `/app/bin/remmina`. The Flatpak per-app data and configuration root is `~/.var/app/org.remmina.Remmina/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Outbound connections are user-configured: RDP commonly TCP 3389, VNC commonly TCP 5900+, SSH TCP 22, and SPICE, X2Go or HTTP/HTTPS use target-specific ports. Avahi discovery can add local-network multicast, and gateway or proxy configuration can change the observed destination. No fixed Remmina vendor relay domain is required for ordinary remote sessions. Correlate /app/bin/remmina and org.remmina.Remmina with stored profile, target IP, protocol negotiation and session timing; a generic connection to port 3389 or 22 alone is weak evidence.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Hiroyuki_Tanaka** [on the package listing](https://flathub.org/apps/org.remmina.Remmina) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Remmina is a community-maintained remote desktop project with public history dating to 2009. Its official site names maintainers Hiroyuki Tanaka, Antenore Gatta and Giovanni Panozzo and displays its branding and screenshots. No incorporated publisher or single project country of origin was established; an individual maintainer’s name or location does not prove corporate domicile. The logo is not evidence of a binary code-signing certificate. [History source](https://en.wikipedia.org/wiki/Remmina) (Third Party). [Flathub package and icon](https://flathub.org/apps/org.remmina.Remmina) (Third party).

## Analyst notes

Exact manifest command is remmina, with upstream v1.4.44 and FreeRDP v3.33.1; first-party CMake installs the remmina executable to bindir. The Linux path /app/bin/remmina is specific to this Flatpak, not every distribution package. NVD keyword searches found no official Remmina CPE or six-month Remmina CVE. FreeRDP CVEs are dependency findings and must be tracked against the bundled version, not included in the Remmina product CVE count. No product-specific Linux signing-certificate subject or project founding country was verified. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review remote host inventory, credential and secret-store handling, MFA at the target or gateway, certificate/host-key verification, clipboard and file redirection, printer/smartcard/SSH-agent forwarding, connection profile files, plugin sources and any local EXEC actions. The Flatpak has broad host and device grants, so remote-session data can cross the local/remote trust boundary. Maintain both Remmina and its bundled FreeRDP library; a recent FreeRDP clipboard-memory advisory does not create a Remmina product CVE, and the reviewed bundled 3.33.1 is newer than that issue’s 3.33.0 fix.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:12:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [WinPR PNG writer: heap out-of-bounds read leaks process heap into the produced PNG (16bpp CF_DIB clipboard sources)](https://github.com/FreeRDP/FreeRDP/security/advisories/GHSA-4g67-jhpc-q5xp) (2026-11-09 UTC): First-party FreeRDP dependency advisory, not a Remmina product CVE. It concerns clipboard image conversion in FreeRDP before 3.33.0; the reviewed Remmina Flatpak manifest pins bundled FreeRDP 3.33.1.

## Sources

- [Remmina Flathub package and icon](https://flathub.org/apps/org.remmina.Remmina) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.remmina.Remmina/blob/master/org.remmina.Remmina.json) (Third party)
- [Product-specific executable mapping](https://gitlab.com/Remmina/Remmina/-/blob/v1.4.44/src/CMakeLists.txt) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://www.remmina.org/) (First party)
- [Publisher or project history](https://en.wikipedia.org/wiki/Remmina) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Remmina) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
