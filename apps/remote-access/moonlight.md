---
title: Moonlight
slug: moonlight
category: remote-access
summary: GameStream-compatible client for streaming applications from a paired host.
vendor: Moonlight Game Streaming Team
website: https://moonlight-stream.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:09:48Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://moonlight-stream.org/
  source_party: first-party
- name: macOS
  scope: Official desktop availability; the reviewed executable path is scoped to the Homebrew cask installation.
  source: https://moonlight-stream.org/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.moonlight_stream.Moonlight
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Moonlight
      role: Moonlight Qt macOS app executable named by the upstream build script
      source: https://github.com/moonlight-stream/moonlight-qt/blob/master/scripts/generate-dmg.sh
      source_party: first-party
    paths:
    - value: /Applications/Moonlight.app/Contents/MacOS/Moonlight
      role: Homebrew cask's default macOS app destination and declared executable; custom app directories may differ
      source: https://formulae.brew.sh/cask/moonlight
      source_party: third-party
  Linux:
    processes:
    - value: moonlight
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.moonlight_stream.Moonlight/blob/master/com.moonlight_stream.Moonlight.json
      source_party: third-party
    paths:
    - value: /app/bin/moonlight
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.moonlight_stream.Moonlight/blob/master/com.moonlight_stream.Moonlight.json
      source_party: third-party
    - value: ~/.var/app/com.moonlight_stream.Moonlight/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Remote heap buffer overflow in Moonlight Qt H.264 SPS fixup path via crafted seq_parameter_set_id
  url: https://github.com/moonlight-stream/moonlight-qt/security/advisories/GHSA-5rvh-v25g-vrgv
  published_utc: '2026-10-04'
  scope_note: First-party advisory for Moonlight Qt versions 6.1.0 and earlier; the client can
    crash after connecting to a malicious streaming host. Fixed in 6.2.0.
---

# Moonlight

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Moonlight+Qt). No exact current NVD CPE was returned for the reviewed Moonlight product search; similar names and dependencies are excluded. NVD returned only historical cpe:2.3:a:moonlight-stream:moonlight_qt\/pc:5.0.0:*:*:*:*:*:*:*; no current 6.x CPE family was established. The current client CVE is separately verified by product-name match and first-party advisory.

## Application brief

Moonlight Qt discovers and pairs with a Sunshine or GameStream-compatible host, then receives low-latency video and audio while sending keyboard, mouse, and controller input. The reviewed Flatpak builds the native moonlight image; the client and host are distinct products. Moonlight states it began as a 2013 US university hackathon project, while the current Qt repository dates to 2018. A 2026 Moonlight Qt advisory fixes parsing of crafted H.264 data from a malicious streaming host in version 6.2.0. [Official product](https://moonlight-stream.org/) (First party); [exact Flathub listing](https://flathub.org/apps/com.moonlight_stream.Moonlight) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://moonlight-stream.org/) (first-party).
- **macOS:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://moonlight-stream.org/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.moonlight_stream.Moonlight) (third-party).

## Endpoint footprint

On macOS, the [upstream DMG build script](https://github.com/moonlight-stream/moonlight-qt/blob/master/scripts/generate-dmg.sh) names the `Moonlight` executable inside `Moonlight.app`. The [Homebrew cask](https://formulae.brew.sh/cask/moonlight) places that app at `/Applications/Moonlight.app` by default and points its command-line link to `Moonlight.app/Contents/MacOS/Moonlight`. The resulting path is `/Applications/Moonlight.app/Contents/MacOS/Moonlight` for that installation; a custom cask app directory or manual installation may differ.

The reviewed [Flatpak manifest](https://github.com/flathub/com.moonlight_stream.Moonlight/blob/master/com.moonlight_stream.Moonlight.json) declares `moonlight` as its launch command. The Linux process inventory includes `moonlight`, with executable path `/app/bin/moonlight`. The Flatpak per-app data and configuration root is `~/.var/app/com.moonlight_stream.Moonlight/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Moonlight documentation lists GameStream host TCP 47984, 47989, and 48010 plus UDP 5353, 47998, 47999, 48000, 48002, and 48010 for discovery and active streams; effective ports can vary with Sunshine configuration. The destination is the paired host, not necessarily a vendor domain. Correlate /app/bin/moonlight with pairing records, host IP, stream ports, and the com.moonlight_stream.Moonlight Flatpak ID.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Moonlight Game Streaming Team** [on the package listing](https://flathub.org/apps/com.moonlight_stream.Moonlight) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The official Moonlight site says Case Western Reserve University students created the project at MHacks in 2013, establishing US origin for the project. The current Moonlight Qt repository began in 2018 and is maintained by the Moonlight Game Streaming Team; a separate incorporated company was not established. Official site and Flathub branding provide iconography, not code-signing proof. [History source](https://moonlight-stream.org/) (First Party). [Flathub package and icon](https://flathub.org/apps/com.moonlight_stream.Moonlight) (Third party).

## Analyst notes

The Flatpak command and native image are moonlight and /app/bin/moonlight. The NVD keyword Moonlight Qt returns a legacy 5.0.0 CPE record; it does not cover the full current version line. CVE-2026-41210 is supported by a product-specific NVD description and the first-party GHSA, not inferred from that old CPE. Do not confuse client CVEs with Sunshine host advisories. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Record allowed streaming hosts, pairing owners, certificate and token handling, permitted controller or input forwarding, audio/video content classification, external-network access, and whether a host can present untrusted media. Require Moonlight Qt 6.2.0 or later for the documented H.264 parser fix and verify host trust separately from client installation.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T19:54:41Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-41210](https://nvd.nist.gov/vuln/detail/CVE-2026-41210) | 2026-10-12 | Moonlight Qt 6.1.0 and earlier can suffer an out-of-bounds heap write when a malicious streaming host sends crafted H.264 SPS data during a victim-initiated session; a reliable client crash is demonstrated, but code execution is not established. Fixed in 6.2.0. | 6.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [Remote heap buffer overflow in Moonlight Qt H.264 SPS fixup path via crafted seq_parameter_set_id](https://github.com/moonlight-stream/moonlight-qt/security/advisories/GHSA-5rvh-v25g-vrgv) (2026-10-04 UTC): First-party advisory for Moonlight Qt versions 6.1.0 and earlier; the client can crash after connecting to a malicious streaming host. Fixed in 6.2.0.

## Sources

- [Moonlight Flathub package and icon](https://flathub.org/apps/com.moonlight_stream.Moonlight) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.moonlight_stream.Moonlight/blob/master/com.moonlight_stream.Moonlight.json) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.moonlight_stream.Moonlight/blob/master/com.moonlight_stream.Moonlight.json) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://moonlight-stream.org/) (First party)
- [Publisher or project history](https://moonlight-stream.org/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Moonlight+Qt) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
