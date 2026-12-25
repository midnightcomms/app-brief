---
title: Characters
slug: gnome-characters
category: utilities
summary: GNOME Linux desktop character map for finding and inserting Unicode characters.
vendor: The GNOME Project
website: https://apps.gnome.org/Characters/
chart_aliases:
- source_type: linux
  source_id: org.gnome.Characters
  name: Characters
  identity_source: https://flathub.org/apps/org.gnome.Characters
  corroboration_source: https://apps.gnome.org/Characters/
  scope_note: The chart item is the org.gnome.Characters desktop Flatpak, rather than another character-map package.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.Characters Flathub Flatpak; distribution packages may use a different installation prefix.
  source: https://flathub.org/apps/org.gnome.Characters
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
      role: GJS interpreter for the Characters launcher; require the exact app script marker because GJS is shared
      source: https://github.com/GNOME/gnome-characters/blob/main/src/meson.build
      source_party: first-party
      command_line_marker: /app/bin/gnome-characters
      require_marker: true
    paths:
    - value: /app/bin/gnome-characters
      role: Flatpak launcher symlink, not a native image; combine with the GJS interpreter and command line
      source: https://github.com/flathub/org.gnome.Characters/blob/master/org.gnome.Characters.json
      source_party: third-party
      detect: false
    - value: /app/share/org.gnome.Characters/org.gnome.Characters
      role: GJS script target derived from upstream Meson installation under the Flatpak app prefix; context only
      source: https://github.com/GNOME/gnome-characters/blob/main/src/org.gnome.Characters.in
      source_party: first-party
      detect: false
    - value: ~/.var/app/org.gnome.Characters/
      role: Flatpak per-user data root, not a process image path
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Characters

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Characters). The reviewed NVD keyword search for GNOME Characters returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[Characters](https://apps.gnome.org/Characters/) is GNOME's graphical character map. Users search by keyword or browse groups such as punctuation and pictures, then copy or insert a selected Unicode character into another application. The exact chart product is the [Flathub `org.gnome.Characters` desktop package](https://flathub.org/apps/org.gnome.Characters), not a generic keyboard picker, another character map, or the GNOME runtime. Its normal work is local text selection; the character chosen may enter a sensitive destination application through the clipboard or input method.

## Operating system support

This card covers **Linux**. GNOME's [product page](https://apps.gnome.org/Characters/) directs users to the Flathub package, and the [manifest](https://github.com/flathub/org.gnome.Characters/blob/master/org.gnome.Characters.json) builds the Linux desktop app. Distribution builds may use `/usr/bin/gnome-characters` instead of the Flatpak `/app` prefix and are outside this path-scoped detection. No native Windows or macOS edition of this exact GNOME product was verified.

## Endpoint footprint

The [current exact-package manifest](https://github.com/flathub/org.gnome.Characters/blob/master/org.gnome.Characters.json) declares ID `org.gnome.Characters`, command `gnome-characters`, GNOME runtime 51, and a Meson build of upstream `gnome-characters` 51.0. Upstream [installs `gnome-characters` as a symlink](https://github.com/GNOME/gnome-characters/blob/main/src/meson.build) to its [GJS script](https://github.com/GNOME/gnome-characters/blob/main/src/org.gnome.Characters.in). With Flatpak's [app prefix `/app`](https://docs.flatpak.org/en/latest/conventions.html), the launcher is `/app/bin/gnome-characters`, while the process image can be the shared `gjs-console` interpreter. The process hunt therefore requires both `gjs-console` and a command line containing the exact launcher path. A build that resolves the symlink to the script target before execution could require a different marker; confirm the observed command line, Flatpak ref, remote, and commit. The `~/.var/app/org.gnome.Characters/` tree is per-user context only.

## Network telemetry

The reviewed manifest does not grant `--share=network`; the documented character search and selection are local. No exclusive domain or network-only presence indicator was established. Attribute any observed outbound traffic to its initiating process before connecting it to this app.

## Signing certificates

No installed executable certificate subject or fingerprint was verified for this Flatpak. The GNOME publisher attribution and Flathub app ID identify the release channel, not a code-signing leaf certificate. Validate package provenance through the Flatpak remote and installed commit.

## Company and iconography

The [GNOME page](https://apps.gnome.org/Characters/) and [Flathub listing](https://flathub.org/apps/org.gnome.Characters) credit **The GNOME Project**. The catalog's GNOME publisher history refers to a community project, not the incorporation of a separate Characters company. The product pages display the Characters app icon and screenshots of its symbol browser; these are business identity cues rather than executable indicators.

## Analyst notes

Correlate the `gjs-console` interpreter, the `/app/bin/gnome-characters` command-line marker, and `org.gnome.Characters` before declaring the chart package installed. A non-ASCII or confusable character in a later file name, command, or URL may have been copied through Characters, but that does not prove the app caused malicious activity. Investigate the destination context separately.

## TPRM intake considerations

**Potential risk.** Direct security exposure is limited compared with credential or remote-control tools. Clipboard use can still place selected symbols into sensitive workflows, and lookalike Unicode characters can complicate review of identifiers or domains. The app uses the GNOME platform and font-rendering stack, so package and dependency patch levels remain relevant.

**Questions and evidence to request.** Confirm approved Flatpak remote and installed revision, update ownership, dependency patch cadence, desktop clipboard policy, accessibility/input needs, software inventory method, and uninstall or rollback process. If used in code or domain administration, ask how confusable Unicode characters are reviewed.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing the `org.gnome.Characters` product. Generic Unicode spoofing research is a workflow risk, not an allegation about this application.

## Sources

- [GNOME Characters product and icon](https://apps.gnome.org/Characters/) (First party; functionality and product identity; reviewed 2026-12-25 UTC)
- [Exact Flathub desktop package](https://flathub.org/apps/org.gnome.Characters) (Third party; Linux package, publisher, release channel; reviewed 2026-12-25 UTC)
- [Current Flathub manifest](https://github.com/flathub/org.gnome.Characters/blob/master/org.gnome.Characters.json) (Third party; exact ID, command, version, permissions; reviewed 2026-12-25 UTC)
- [Upstream GJS launcher install rule](https://github.com/GNOME/gnome-characters/blob/main/src/meson.build) (First party; symlink and script directory; reviewed 2026-12-25 UTC)
- [Upstream GJS script shebang](https://github.com/GNOME/gnome-characters/blob/main/src/org.gnome.Characters.in) (First party; interpreter; reviewed 2026-12-25 UTC)
- [Flatpak application prefix and per-app conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; package path convention; reviewed 2026-12-25 UTC)
