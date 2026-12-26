---
title: Speech Note
slug: speech-note
category: productivity
summary: Offline speech transcription, speech synthesis, and translation notebook for Linux.
vendor: Michal Kosciesza
website: https://mkiol.net/speechnote/
chart_aliases:
- source_type: linux
  source_id: net.mkiol.SpeechNote
  name: Speech Note
  identity_source: https://flathub.org/apps/net.mkiol.SpeechNote
  corroboration_source: https://github.com/mkiol/dsnote/blob/main/cmake/install_desktop.cmake
  scope_note: Exact stable Flathub net.mkiol.SpeechNote package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact net.mkiol.SpeechNote Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/net.mkiol.SpeechNote
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: dsnote
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/net.mkiol.SpeechNote/blob/master/net.mkiol.SpeechNote.yaml
      source_party: third-party
    paths:
    - value: /app/bin/dsnote
      role: Upstream desktop CMake rule installs the dsnote target into bin
      source: https://github.com/mkiol/dsnote/blob/main/cmake/install_desktop.cmake
      source_party: first-party
    - value: ~/.var/app/net.mkiol.SpeechNote/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Speech Note

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Speech+Note). The reviewed NVD search returned no exact current CPE for Speech Note scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/net.mkiol.SpeechNote) and [exact package manifest](https://github.com/flathub/net.mkiol.SpeechNote/blob/master/net.mkiol.SpeechNote.yaml) establish the Linux desktop product identity. Speech Note records and edits notes using speech-to-text, text-to-speech, and machine translation. The Flathub page says core voice and text processing runs locally, but its latest release also adds import from HTTP or HTTPS URLs and the package can download speech models. The exact chart identity is `net.mkiol.SpeechNote`, not any generically named note app.

## Operating system support

This card covers the **Linux** desktop Flatpak `net.mkiol.SpeechNote`. The [package listing](https://flathub.org/apps/net.mkiol.SpeechNote) and [manifest](https://github.com/flathub/net.mkiol.SpeechNote/blob/master/net.mkiol.SpeechNote.yaml) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The exact manifest declares `net.mkiol.SpeechNote` and launch command `dsnote` and builds the upstream CMake project. The expected packaged image is `/app/bin/dsnote` under the Flatpak prefix. Confirm the executable and installed ref on an endpoint; speech-model files and runtime libraries are dependencies, not independent proof of the application. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/net.mkiol.SpeechNote/`; that folder is context rather than an executable indicator.

## Network telemetry

The manifest grants network access. Model downloads and the release’s URL-import feature can reach user-selected hosts even though local speech processing need not send note content to a service. Inspect process-initiated flows and chosen import/model sources; do not assume all traffic is absent or all notes are uploaded.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/net.mkiol.SpeechNote/blob/master/net.mkiol.SpeechNote.yaml) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The Flathub listing identifies Michal Kosciesza and reports verified ownership of the package ID through mkiol.net. The Speech Note microphone/note icon and screenshots are on Flathub. No separate incorporated company, founding year, or country was verified.

## Analyst notes

Use the exact Flatpak ID `net.mkiol.SpeechNote` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Audio, transcripts, translations, and note contents can include regulated or confidential data. Model downloads, microphone permission, clipboard insertion, and URL import add data and supply-chain review points.

**Questions and evidence to request.** Confirm local processing configuration, approved model sources and hashes, microphone and clipboard access, note encryption/storage, URL-import policy, data retention, sharing, package update owner, and accessibility use case.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://mkiol.net/speechnote/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/net.mkiol.SpeechNote) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/net.mkiol.SpeechNote/blob/master/net.mkiol.SpeechNote.yaml) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/mkiol/dsnote/blob/main/CMakeLists.txt) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/mkiol/dsnote/blob/main/cmake/install_desktop.cmake) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
