---
title: ytDownloader
slug: ytdownloader
category: media
summary: Desktop GUI that invokes yt-dlp and media tools to download, convert, and organize audio and video from supported sites.
vendor: aandrew-me
website: https://github.com/aandrew-me/ytDownloader
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package io.github.aandrew_me.ytdn; process and path are scoped to this Electron Flatpak.
  source: https://flathub.org/api/v2/appstream/io.github.aandrew_me.ytdn
  source_party: third-party
- name: Windows
  scope: First-party Windows Store, EXE and MSI distribution; no Windows channel process/path pair reviewed here.
  source: https://github.com/aandrew-me/ytDownloader
  source_party: first-party
- name: macOS
  scope: First-party macOS release; no reviewed Mac app-bundle executable/path pair here.
  source: https://github.com/aandrew-me/ytDownloader
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: ytdownloader
      role: Electron application image invoked by the reviewed Flatpak run.sh wrapper; require its same-package path marker.
      source: https://github.com/flathub/io.github.aandrew_me.ytdn/blob/master/io.github.aandrew_me.ytdn.yml
      source_party: third-party
      command_line_marker: /app/main/ytdownloader
      require_marker: true
    paths:
    - value: /app/main/ytdownloader
      role: Bundled Electron image invoked by the Flathub wrapper; context for the guarded process detection.
      source: https://github.com/flathub/io.github.aandrew_me.ytdn/blob/master/io.github.aandrew_me.ytdn.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/io.github.aandrew_me.ytdn/
      role: Per-app Flatpak data root; may contain settings and downloader state, context only.
      source: https://flathub.org/api/v2/appstream/io.github.aandrew_me.ytdn
      source_party: third-party
      detect: false
recent_research: []
---

# ytDownloader

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ytDownloader). Exact ytDownloader CPE search returned zero dictionary entries on 2026-12-10. Its historical April 2026 CVEs are outside this publication window, and yt-dlp is a separate dependency and product family.

## Application brief

[ytDownloader](https://github.com/aandrew-me/ytDownloader) is an Electron desktop interface around site extraction and media conversion. Users paste video or playlist links, select formats, download files, and optionally compress media. The developer describes support for hundreds of sites and Linux, Windows and macOS builds. The [Flathub appstream record](https://flathub.org/api/v2/appstream/io.github.aandrew_me.ytdn) identifies the exact Linux desktop package **`io.github.aandrew_me.ytdn`**. A running downloader process proves local execution, not that a particular website, account or file was accessed.

## Operating system support

The [project lists Linux, Windows and macOS](https://github.com/aandrew-me/ytDownloader) distribution channels. The Linux Flathub build is the reviewed package. Its [manifest](https://github.com/flathub/io.github.aandrew_me.ytdn/blob/master/io.github.aandrew_me.ytdn.yml) declares a `run.sh` command and builds the Electron app into `/app/main`. Native Linux packages, Windows installer and Store builds, and the macOS application have different footprints; this card does not generate those platform detections. The upstream README says its macOS build was unsigned at the time of that statement; verify the current binary before policy decisions.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/io.github.aandrew_me.ytdn/blob/master/io.github.aandrew_me.ytdn.yml) installs **`/app/bin/run.sh`** and defines its wrapper to invoke **`/app/main/ytdownloader`** through `zypak-wrapper.sh`. The likely sustained process name is **`ytdownloader`**; the generated search requires the explicit image path marker to avoid promoting a generic name. The manifest persists `.ytDownloader` and grants access to the download directory; investigate **`~/.var/app/io.github.aandrew_me.ytdn/`** and user-selected output paths. Browser cookies can be imported by choice, according to the [project's cookies guide](https://github.com/aandrew-me/ytDownloader/wiki/Cookies-Guide), so collection and credential handling need case-specific review.


For **macOS**, the project distributes a desktop build, but this review did not verify a current bundle image path or signing identity. Confirm the installed package before hunting by Mac process name.

## Network telemetry

This downloader contacts the user-selected media site and may contact update or extractor endpoints; traffic is not limited to a stable vendor domain. The [manifest](https://github.com/flathub/io.github.aandrew_me.ytdn/blob/master/io.github.aandrew_me.ytdn.yml) grants network access and bundles FFmpeg libraries. The project can use system `yt-dlp` and FFmpeg settings, which can alter child processes and destinations. Attribute a download to the guarded application process, child tool command line, requested URL, and created output file. A YouTube or CDN hostname alone cannot establish ytDownloader presence.

## Signing certificates

No installed Linux Flatpak signing certificate, Windows Authenticode leaf, or macOS code-signing leaf was sampled. The Flathub package label and [project repository](https://github.com/aandrew-me/ytDownloader) establish maintainer identity **aandrew-me**, not a certificate subject. The project's macOS installation section says that build was unsigned when written; this does not prove the state of a later build. Check hashes, Flatpak remote and revision, and actual installer signatures before creating signer queries.

## Company and iconography

ytDownloader is an open-source project maintained under the **aandrew-me** GitHub identity. A verified incorporated company, founding date, and country of origin were not established from the reviewed project or store sources. Do not infer a legal entity from its GitHub account or distribution host. The [project icon](https://flathub.org/apps/io.github.aandrew_me.ytdn) is video/download-themed; the full Flatpak ID is the reliable identity cue because several unrelated products share downloader imagery and names.

## Analyst notes

The Flathub package combines Electron, a downloader engine, bundled Node and FFmpeg components, and optional use of local system tools. Its [manifest](https://github.com/flathub/io.github.aandrew_me.ytdn/blob/master/io.github.aandrew_me.ytdn.yml) exposes a downloads folder and network access. Check actual package revision and engine versions before applying upstream advisories. Downloaded media and metadata may be untrusted; follow child tool execution and file writes during a hunt. April 2026 ytDownloader vulnerability reports were outside this six-month publication window and should not be represented as newly published findings.

## TPRM intake considerations

**Potential risk.** Employees can ingest content from arbitrary media sites, save large files to managed endpoints, and optionally supply logged-in browser cookies. The app's Electron and media parsing stack, downloaded content, dynamic extractor behavior, and broad network destinations expand its risk surface. Download activity may also raise contractual or copyright questions for business use.

**Questions and evidence to request.** Record the approved use case, allowed source sites, content ownership, cookie-import policy, download destination and retention, yt-dlp/FFmpeg update route, Flatpak sandbox overrides, auto-update behavior, child-process logging, data egress controls, security contact, incident response owner, and vulnerability patch SLA. Confirm the deployed package ref and version, not only the familiar UI label.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T14:02:40Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month report was verified as specifically describing malware abuse or a newly published vulnerability in the official **ytDownloader** client. The [project's July 2026 cookie-import guide](https://github.com/aandrew-me/ytDownloader/wiki/Cookies-Guide) is relevant to account-data exposure but is user documentation, not threat intelligence. Assess `yt-dlp` and FFmpeg advisories against the actual versions bundled or invoked by a deployed build.

## Sources

- [ytDownloader project features and platform support](https://github.com/aandrew-me/ytDownloader) (First party)
- [ytDownloader cookie handling guide](https://github.com/aandrew-me/ytDownloader/wiki/Cookies-Guide) (First party)
- [Exact Flathub desktop package and icon](https://flathub.org/api/v2/appstream/io.github.aandrew_me.ytdn) (Third party)
- [Flatpak wrapper, executable path, permissions and build](https://github.com/flathub/io.github.aandrew_me.ytdn/blob/master/io.github.aandrew_me.ytdn.yml) (Third party)
- [NVD ytDownloader CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ytDownloader) (Third party)
