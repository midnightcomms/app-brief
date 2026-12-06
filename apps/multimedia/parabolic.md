---
title: Parabolic
slug: parabolic
category: multimedia
summary: Native desktop frontend for yt-dlp that downloads web video and audio.
vendor: Nickvision
website: https://nickvision.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://github.com/NickvisionApps/Parabolic/blob/2026.5.0/README.md
  source_party: first-party
- name: macOS
  scope: Official macOS app bundle; project packaging script and Info.plist identify its executable.
  source: https://github.com/NickvisionApps/Parabolic/releases
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.nickvision.tubeconverter
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Nickvision.Parabolic.GNOME
      role: Main executable in project-produced macOS app bundle
      source: https://github.com/NickvisionApps/Parabolic/blob/main/resources/macos/publish-and-package.sh
      source_party: first-party
    paths:
    - value: /Applications/Parabolic.app/Contents/MacOS/Nickvision.Parabolic.GNOME
      role: Project macOS app bundle executable when copied to Applications
      source: https://github.com/NickvisionApps/Parabolic/blob/main/resources/macos/publish-and-package.sh
      source_party: first-party
  Linux:
    processes:
    - value: Nickvision.Parabolic.GNOME
      role: Reviewed Flathub launch process
      source: https://github.com/NickvisionApps/Parabolic/blob/2026.5.0/resources/linux/publish-and-install.sh
      source_party: first-party
    paths:
    - value: /app/lib/org.nickvision.tubeconverter/Nickvision.Parabolic.GNOME
      role: Reviewed Flathub launch executable image
      source: https://github.com/NickvisionApps/Parabolic/blob/2026.5.0/resources/linux/publish-and-install.sh
      source_party: first-party
    - value: ~/.var/app/org.nickvision.tubeconverter/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'yt-dlp: Arbitrary code execution via manifest downloads with aria2c'
  url: https://github.com/yt-dlp/yt-dlp/security/advisories/GHSA-vx4q-3cr2-7cg2
  published_utc: '2026-06-09'
  scope_note: Upstream yt-dlp dependency advisory for CVE-2026-50574, not a Parabolic product
    CVE. Current Flathub manifest pins affected yt-dlp 2026.3.17 and bundles aria2; exploitation
    requires the aria2c external downloader with an HLS/DASH manifest. Effective yt-dlp version
    can be updated at runtime.
- title: 'yt-dlp: File Downloader cookie leak with curl'
  url: https://github.com/yt-dlp/yt-dlp/security/advisories/GHSA-f7j3-774f-rfhj
  published_utc: '2026-06-09'
  scope_note: Upstream yt-dlp dependency advisory for CVE-2026-50019, not a Parabolic product
    CVE. The pinned yt-dlp version predates the fix; exposure requires the curl external downloader
    with affected cookie/URL conditions, which was not established for default Parabolic operation.
---

# Parabolic

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Nickvision+Parabolic). No exact current NVD CPE was returned for the reviewed Parabolic product search; similar names and dependencies are excluded.

## Application brief

Parabolic is a C#/GTK desktop frontend to yt-dlp. It discovers and downloads video or audio from user-selected supported sites, handles concurrent jobs and playlists, and can save subtitles, thumbnails and metadata or convert output through FFmpeg. The reviewed org.nickvision.tubeconverter Flatpak builds Parabolic source tag 2026.5.0 as a self-contained .NET application. Its launcher /app/bin/org.nickvision.tubeconverter executes the native image /app/lib/org.nickvision.tubeconverter/Nickvision.Parabolic.GNOME. The manifest also bundles yt-dlp, aria2, FFmpeg and Deno; these helpers are not unique application-presence indicators. [Official product](https://nickvision.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.nickvision.tubeconverter) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://github.com/NickvisionApps/Parabolic/blob/2026.5.0/README.md) (first-party).
- **macOS:** Official macOS app bundle; project packaging script and Info.plist identify its executable. [Source](https://github.com/NickvisionApps/Parabolic/releases) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.nickvision.tubeconverter) (third-party).

## Endpoint footprint

The [project macOS packaging script](https://github.com/NickvisionApps/Parabolic/blob/main/resources/macos/publish-and-package.sh) names the bundle `Parabolic.app`, publishes `Nickvision.Parabolic.GNOME` into `Contents/MacOS`, and substitutes that name into [CFBundleExecutable](https://github.com/NickvisionApps/Parabolic/blob/main/resources/macos/Info.plist). The detection path assumes the user copies the official bundle into `/Applications`; alternate install locations differ. (First party).

The reviewed [Flatpak manifest](https://github.com/flathub/org.nickvision.tubeconverter/blob/master/org.nickvision.tubeconverter.json) declares `org.nickvision.tubeconverter` as its launch command. The Linux process inventory includes `Nickvision.Parabolic.GNOME`, with executable path `/app/lib/org.nickvision.tubeconverter/Nickvision.Parabolic.GNOME`. The Flatpak per-app data and configuration root is `~/.var/app/org.nickvision.tubeconverter/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flatpak grants network access and yt-dlp reaches user-selected media websites, platform APIs and content-delivery hosts; no fixed destination set covers its supported sites. The app may retrieve thumbnails and metadata separately from the yt-dlp download flow. Proxy configuration applies to the downloader but a 2026 project issue reports an internal HttpClient thumbnail path that did not honor a configured SOCKS5 proxy; validate current builds before relying on a single proxy boundary. Updates to dependencies and optional browser integration can add traffic. Correlate destination with the Parabolic native process and yt-dlp/aria2 child ancestry; a media host alone does not prove Parabolic.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Nickvision** [on the package listing](https://flathub.org/apps/org.nickvision.tubeconverter) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Nickvision describes itself as a collection of native apps and names Nicholas Logozzo as founder, with other developers and a designer. Its project site lists Parabolic among the apps. The GitHub repository was created in 2021 and establishes the reviewed project timeline, not a corporate founding year. Its iconography is supplied in the Linux source as org.nickvision.tubeconverter SVG variants. No incorporated entity, headquarters country or Flatpak signer was verified. [History source](https://api.github.com/repos/NickvisionApps/Parabolic) (Third Party). [Flathub package and icon](https://flathub.org/apps/org.nickvision.tubeconverter) (Third party).

## Analyst notes

Exact chart identity is org.nickvision.tubeconverter; the upstream brand is Parabolic. The Flatpak command is a shell launcher, while its sourced native image is Nickvision.Parabolic.GNOME at /app/lib/org.nickvision.tubeconverter/Nickvision.Parabolic.GNOME. Upstream supports Windows, macOS and Linux; this chart entry is the Linux Flatpak. The upstream project repository dates to 2021-12-18; Nickvision names Nicholas Logozzo as founder, but a project country or incorporation was not established. The source installs org.nickvision.tubeconverter.svg and variant icons. No code-signing subject was verified for the reviewed Flatpak; signing of other OS packages is not inferred. NVD exact Nickvision Parabolic CPE and product-name CVE queries returned zero on 2026-12-06, after retrying an initial 429. No app-specific CVE is asserted. Dependency CVE-2026-50574 is conditional on yt-dlp using aria2c for fragmented manifest formats and is excluded from the Parabolic product CVE count. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review the broad set of third-party sites reached, copyright and terms-of-service policy, downloaded-media scanning, output storage and retention, proxy behavior, and browser-extension integration. The Flatpak grants read-only access to Brave, Chrome, Chromium, Edge, Firefox, Opera and Vivaldi profile directories so yt-dlp can import cookies; read-only still permits exposure of session secrets. It also can write Downloads and talk to the desktop secret service. Review plugin and yt-dlp update provenance. The current manifest pins yt-dlp 2026.3.17, below the June 9 2026 fixes; optional aria2c use with fragmented manifests triggers CVE-2026-50574 in that dependency. The packaged version does not prove the effective runtime version because Parabolic can update yt-dlp. Inventory installed versions and whether aria2c is enabled.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:20:13Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [yt-dlp: Arbitrary code execution via manifest downloads with aria2c](https://github.com/yt-dlp/yt-dlp/security/advisories/GHSA-vx4q-3cr2-7cg2) (2026-06-09 UTC): Upstream yt-dlp dependency advisory for CVE-2026-50574, not a Parabolic product CVE. Current Flathub manifest pins affected yt-dlp 2026.3.17 and bundles aria2; exploitation requires the aria2c external downloader with an HLS/DASH manifest. Effective yt-dlp version can be updated at runtime.
- [yt-dlp: File Downloader cookie leak with curl](https://github.com/yt-dlp/yt-dlp/security/advisories/GHSA-f7j3-774f-rfhj) (2026-06-09 UTC): Upstream yt-dlp dependency advisory for CVE-2026-50019, not a Parabolic product CVE. The pinned yt-dlp version predates the fix; exposure requires the curl external downloader with affected cookie/URL conditions, which was not established for default Parabolic operation.

## Sources

- [Parabolic Flathub package and icon](https://flathub.org/apps/org.nickvision.tubeconverter) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.nickvision.tubeconverter/blob/master/org.nickvision.tubeconverter.json) (Third party)
- [Product-specific executable mapping](https://github.com/NickvisionApps/Parabolic/blob/2026.5.0/resources/linux/publish-and-install.sh) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/NickvisionApps/Parabolic/blob/2026.5.0/README.md) (First party)
- [Publisher or project history](https://api.github.com/repos/NickvisionApps/Parabolic) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Nickvision+Parabolic) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
