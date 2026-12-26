---
title: Audio Player
slug: gnome-decibels
category: music
summary: GNOME Decibels local audio player with waveform navigation and playback speed control.
vendor: The GNOME Project
website: https://apps.gnome.org/Decibels/
chart_aliases:
- source_type: linux
  source_id: org.gnome.Decibels
  name: Audio Player
  identity_source: https://flathub.org/apps/org.gnome.Decibels
  corroboration_source: https://github.com/flathub/org.gnome.Decibels/blob/master/org.gnome.Decibels.json
  scope_note: Exact stable Flathub org.gnome.Decibels package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.Decibels Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.gnome.Decibels
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gjs-console
      role: Shared interpreter; require exact app launcher marker
      source: https://github.com/flathub/org.gnome.Decibels/blob/master/org.gnome.Decibels.json
      source_party: third-party
      command_line_marker: /app/bin/org.gnome.Decibels
      require_marker: true
    paths:
    - value: /app/bin/org.gnome.Decibels
      role: Exact Flatpak launcher command; upstream Meson install rule establishes its bin path, so use it only as a guarded interpreter marker
      source: https://github.com/flathub/org.gnome.Decibels/blob/master/org.gnome.Decibels.json
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.gnome.Decibels/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Audio Player

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Audio+Player). The reviewed NVD search returned no exact current CPE for Audio Player scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.gnome.Decibels) and [exact package manifest](https://github.com/flathub/org.gnome.Decibels/blob/master/org.gnome.Decibels.json) establish the Linux desktop product identity. Decibels is GNOME’s focused local audio player. Its product page describes opening audio files, waveform navigation, and speed changes. The chart calls it “Audio Player”; the exact desktop package is `org.gnome.Decibels`, which avoids conflating it with other apps using that generic display name.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.gnome.Decibels`. The [package listing](https://flathub.org/apps/org.gnome.Decibels) and [manifest](https://github.com/flathub/org.gnome.Decibels/blob/master/org.gnome.Decibels.json) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The exact Flatpak manifest declares `org.gnome.Decibels` and command `org.gnome.Decibels`. Upstream Meson installs a GJS launcher under the application bindir; the launcher script has a GJS shebang. On the Flatpak build this gives `/app/bin/org.gnome.Decibels`, but the process image may be shared `gjs-console`. The selector therefore requires the launcher path in the command line as well as the interpreter. Confirm the actual shebang resolution on a sampled endpoint before making a negative presence claim. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.gnome.Decibels/`; that folder is context rather than an executable indicator.

## Network telemetry

The product is designed for local audio playback. The reviewed package manifest does not establish a product-specific cloud service or exclusive network endpoint. Streaming or file-source traffic initiated elsewhere should not be attributed to Decibels from the audio format or host alone.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.gnome.Decibels/blob/master/org.gnome.Decibels.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The GNOME Project publishes Decibels as part of its application catalog. GNOME is a community project; no separate Decibels company, product founding year, or country of origin was established. Its waveform/player icon and screenshots appear on the GNOME and Flathub product pages.

## Analyst notes

Use the exact Flatpak ID `org.gnome.Decibels` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Opening untrusted audio exercises multimedia parsers. Local audio files and recently opened file metadata may reveal sensitive meeting or voice content.

**Questions and evidence to request.** Confirm the business need for audio playback, permitted file locations, update ownership for the app and GStreamer/codec dependencies, file handling policy, telemetry retention, and uninstall process.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://apps.gnome.org/Decibels/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.gnome.Decibels) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.gnome.Decibels/blob/master/org.gnome.Decibels.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/GNOME/decibels/blob/main/src/meson.build) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/GNOME/decibels/blob/main/src/meson.build) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
