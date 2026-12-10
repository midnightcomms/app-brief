---
title: Greenlight (Xbox streaming)
slug: greenlight-xbox
category: gaming
summary: Open-source desktop client for Xbox Cloud Gaming and home-console streaming.
vendor: UnknownSKL
website: https://github.com/unknownskl/greenlight
chart_aliases:
- source_type: linux
  source_id: io.github.unknownskl.greenlight
  name: Greenlight
  identity_source: https://flathub.org/apps/io.github.unknownskl.greenlight
  corroboration_source: https://github.com/flathub/io.github.unknownskl.greenlight/blob/master/io.github.unknownskl.greenlight.yml
  scope_note: The Flathub title Greenlight is the Xbox streaming client scoped in this brief; its Linux image is /app/main/greenlight-desktop.
updated: '2026-12-10'
updated_utc: '2026-12-10T14:03:11Z'
supported_os:
- name: Linux
  scope: Exact Flathub io.github.unknownskl.greenlight desktop Flatpak; upstream also publishes AppImage and Debian assets.
  source: https://flathub.org/apps/io.github.unknownskl.greenlight
  source_party: third-party
- name: macOS
  scope: Upstream v2.4.2 universal DMG distribution; this is separate from the Linux Flatpak and its executable path.
  source: https://github.com/unknownskl/greenlight/releases/tag/v2.4.2
  source_party: first-party
- name: Windows
  scope: Upstream v2.4.2 Windows ZIP and Setup EXE assets; installer name is not the resident client process.
  source: https://github.com/unknownskl/greenlight/releases/tag/v2.4.2
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: greenlight-desktop
      role: Actual Electron executable launched by the exact Flathub wrapper
      source: https://github.com/flathub/io.github.unknownskl.greenlight/blob/master/io.github.unknownskl.greenlight.yml
      source_party: third-party
    paths:
    - value: /app/main/greenlight-desktop
      role: Exact Flathub executable target in the launch wrapper
      source: https://github.com/flathub/io.github.unknownskl.greenlight/blob/master/io.github.unknownskl.greenlight.yml
      source_party: third-party
    - value: /app/bin/run.sh
      role: Exact Flathub wrapper installed by its manifest; generic filename, context only
      source: https://github.com/flathub/io.github.unknownskl.greenlight/blob/master/io.github.unknownskl.greenlight.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/io.github.unknownskl.greenlight/
      role: Standard per-user Flatpak data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Greenlight (Xbox streaming)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Greenlight+Xbox+Cloud). Exact NVD CPE searches for Greenlight Xbox Cloud, unknownskl Greenlight, and greenlight-desktop returned zero results on 2026-12-10. This does not include the retired Steam Greenlight brand or Xbox/Microsoft components.

## Application brief

[Greenlight](https://github.com/unknownskl/greenlight) is an unofficial desktop client for Xbox Cloud Gaming and streaming from a user's own Xbox console. It wraps the `xbox-xcloud-player` implementation and supports video, audio, controller input, and friends-list functions. The exact chart item is the Linux Flatpak `io.github.unknownskl.greenlight`. The upstream project explicitly says it is unaffiliated with Microsoft or Xbox, and this application is distinct from the historical Steam Greenlight service and other “Greenlight” products.

## Operating system support

The [upstream project](https://github.com/unknownskl/greenlight) states Linux, macOS, and Windows support. Its [v2.4.2 release](https://github.com/unknownskl/greenlight/releases/tag/v2.4.2) provides a macOS universal DMG, Windows setup EXE and ZIP, Linux AppImage and Debian package, plus a Flatpak bundle. The chart-specific [Flathub listing](https://flathub.org/apps/io.github.unknownskl.greenlight) is Linux only. A cross-platform product name does not make a Linux Flatpak process path a valid Windows or macOS indicator.

## Endpoint footprint

The [exact Flathub manifest](https://github.com/flathub/io.github.unknownskl.greenlight/blob/master/io.github.unknownskl.greenlight.yml) declares `app-id: io.github.unknownskl.greenlight` and command `run.sh`. Its wrapper invokes `/app/main/greenlight-desktop`, the most precise reviewed Linux executable path. The manifest installs the wrapper as `/app/bin/run.sh`; that generic filename should be correlated with the Flatpak ID, not searched alone. The standard per-user data root is `~/.var/app/io.github.unknownskl.greenlight/`. The Windows `Greenlight-Setup-2.4.2.exe` release asset is an installer, not proof of the running client binary name; a current Windows/macOS runtime name or installation folder was not independently verified for this package.

## Network telemetry

Greenlight must contact Xbox cloud gaming services for cloud play and may establish a session with a local Xbox for home-console streaming. The [manifest](https://github.com/flathub/io.github.unknownskl.greenlight/blob/master/io.github.unknownskl.greenlight.yml) grants `--share=network`. Remote endpoints and stream peers depend on account, region, and session; no product-exclusive stable FQDN was verified. Generic Microsoft/Xbox domains alone do not prove Greenlight installation. Correlate network flows with the exact Flatpak ID, `greenlight-desktop` process, and a user-initiated streaming session.

## Signing certificates

No product-specific executable signer subject or leaf certificate was verified for the reviewed Linux Flatpak or the current Windows/macOS release assets. The GitHub release's verified **commit** signature is source-history provenance, not a signer for the downloaded desktop binaries. Validate the installed package remote and distribution origin before using publisher identity as a trust signal.

## Company and iconography

The [upstream repository](https://github.com/unknownskl/greenlight) and [Flathub listing](https://flathub.org/apps/io.github.unknownskl.greenlight) attribute the app to **UnknownSKL**. No incorporated company, founding year, or country of origin was established for this project. Flathub displays the Greenlight logo, and the [manifest](https://github.com/flathub/io.github.unknownskl.greenlight/blob/master/io.github.unknownskl.greenlight.yml) installs a 512-pixel app icon. Neither the icon nor the Xbox branding implies Microsoft publication.

## Analyst notes

Require the Linux Flatpak ID together with `/app/main/greenlight-desktop` or corresponding process telemetry. Distinguish the official source project, its Flathub build, and Microsoft gaming services. A Greenlight name match to an unrelated product, a game stream, or the Windows installer asset should not be promoted to installed-client presence.

## TPRM intake considerations

**Potential risk.** Users authenticate to gaming services and stream video, audio, and controller data through a third-party client. The [Flatpak permissions](https://github.com/flathub/io.github.unknownskl.greenlight/blob/master/io.github.unknownskl.greenlight.yml) include network, Bluetooth, access to all devices, audio/display sockets, and read-only udev access. Controller and device permissions are operationally relevant and broader than a simple web page. The app is unaffiliated with Microsoft, so account-token handling, release provenance, and update ownership need review.

**Questions and evidence to request.** Record business need, allowed users/devices, Microsoft account and token handling, remote-versus-local streaming use, network egress and peer controls, Flatpak permission acceptance, maintainer and release channel, vulnerability reporting and update cadence, source-to-binary provenance, incident contacts, and removal/rollback process. Ask whether a personal gaming account or console is being used on a managed workstation.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T14:03:11Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware research was verified as specifically targeting this UnknownSKL Greenlight application. NVD exact product CPE searches and segmented six-month CVE keyword searches returned no matches on 2026-12-10. Microsoft Xbox service or Electron dependency advisories have separate product scope and must not be counted as Greenlight CVEs without a matching affected build.

## Sources

- [UnknownSKL Greenlight upstream repository and support statement](https://github.com/unknownskl/greenlight) (First party)
- [UnknownSKL Greenlight v2.4.2 release assets](https://github.com/unknownskl/greenlight/releases/tag/v2.4.2) (First party)
- [Exact Flathub Greenlight application](https://flathub.org/apps/io.github.unknownskl.greenlight) (Third party)
- [Exact Flathub manifest, executable, and permissions](https://github.com/flathub/io.github.unknownskl.greenlight/blob/master/io.github.unknownskl.greenlight.yml) (Third party)
- [NVD exact Greenlight Xbox Cloud CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Greenlight+Xbox+Cloud) (Third party)
