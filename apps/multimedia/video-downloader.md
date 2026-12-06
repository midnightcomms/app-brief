---
title: Video Downloader
slug: video-downloader
category: multimedia
summary: Linux desktop interface for yt-dlp video and playlist downloads.
vendor: Unrud
website: https://github.com/Unrud/video-downloader
updated: '2026-12-06'
updated_utc: '2026-12-06T20:00:05Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.github.unrud.VideoDownloader
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: video-downloader
      role: Reviewed Flathub launch process
      source: https://github.com/Unrud/video-downloader/blob/master/src/meson.build
      source_party: first-party
      command_line_marker: /app/bin/video-downloader
    paths:
    - value: /app/bin/video-downloader
      role: Reviewed Flathub launch executable image
      source: https://github.com/Unrud/video-downloader/blob/master/src/meson.build
      source_party: first-party
    - value: ~/.var/app/com.github.unrud.VideoDownloader/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Video Downloader

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Unrud+Video+Downloader). No exact current NVD CPE was returned for the reviewed Video Downloader product search; similar names and dependencies are excluded.

## Application brief

Video Downloader is a GTK/Libadwaita desktop application that drives yt-dlp to extract and save web videos, playlists or MP3 audio. It accepts site URLs and can handle private or password-protected videos, so source-specific credentials may pass through the downloader workflow. The reviewed Flatpak builds the first-party Meson project, installs the Python video-downloader script in /app/bin, and bundles yt-dlp, yt-dlp-ejs and Deno. The script has a Python shebang and loads the video_downloader module; it is not a native ELF image. [Official product](https://github.com/Unrud/video-downloader) (First party); [exact Flathub listing](https://flathub.org/apps/com.github.unrud.VideoDownloader) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.github.unrud.VideoDownloader) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.github.unrud.VideoDownloader/blob/master/com.github.unrud.VideoDownloader.json) declares `video-downloader` as its launch command. The Linux process inventory includes `video-downloader`, with executable path `/app/bin/video-downloader`. The Flatpak per-app data and configuration root is `~/.var/app/com.github.unrud.VideoDownloader/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Destination hosts depend on the supplied page URL, yt-dlp extractor redirects, media CDN locations and optional authentication; there is no fixed Video Downloader service domain. Correlate /app/bin/video-downloader command-line or package-ID evidence with user-supplied URL, resulting network destination and output under the allowed download directory. A YouTube or generic CDN connection alone cannot establish this application.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Unrud** [on the package listing](https://flathub.org/apps/com.github.unrud.VideoDownloader) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Unrud maintains the open-source Video Downloader project; the launcher source carries a 2019 copyright and the public repository was created in June 2019. No incorporated company, publisher country, or cryptographic signing certificate for the reviewed Flatpak build was established. The Flathub icon and developer label identify catalog branding, not a signer. [History source](https://github.com/Unrud/video-downloader/blob/master/src/video-downloader.in) (First Party). [Flathub package and icon](https://flathub.org/apps/com.github.unrud.VideoDownloader) (Third party).

## Analyst notes

The first-party src/meson.build installs the configured video-downloader.in Python script to the bindir; the Linux package prefix places it at /app/bin/video-downloader. The EDR image may be python3 and the launcher path may only appear in command-line telemetry. No Windows or macOS package was established for this product. NVD exact Unrud Video Downloader CPE and six-month product-CVE searches returned no matches; yt-dlp dependency findings are not counted as Video Downloader CVEs. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review permitted source sites, copyright and content policy, handling of private-video credentials, URLs and cookies, yt-dlp extractor changes, bundled Deno execution, download retention and malware scanning of saved content. The Flatpak permits network access but scopes filesystem writes to the VideoDownloader subdirectory under XDG Downloads; inspect user-granted overrides and updater ownership. Dependency advisories need a separate affected-version check before being counted as product CVEs.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:00:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Video Downloader Flathub package and icon](https://flathub.org/apps/com.github.unrud.VideoDownloader) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.github.unrud.VideoDownloader/blob/master/com.github.unrud.VideoDownloader.json) (Third party)
- [Product-specific executable mapping](https://github.com/Unrud/video-downloader/blob/master/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/com.github.unrud.VideoDownloader) (Third party)
- [Publisher or project history](https://github.com/Unrud/video-downloader/blob/master/src/video-downloader.in) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Unrud+Video+Downloader) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
