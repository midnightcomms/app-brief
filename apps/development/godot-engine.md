---
title: Godot Engine
slug: godot-engine
category: development
summary: Open-source game engine and editor for creating 2D and 3D interactive projects.
vendor: Godot Foundation / Godot community
website: https://godotengine.org/
chart_aliases:
- source_type: linux
  source_id: org.godotengine.Godot
  name: Godot Engine
  identity_source: https://flathub.org/apps/org.godotengine.Godot
  corroboration_source: https://github.com/flathub/org.godotengine.Godot/blob/master/org.godotengine.Godot.yaml
  scope_note: Exact stable Flathub org.godotengine.Godot package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.godotengine.Godot Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.godotengine.Godot
  source_party: third-party
- name: Windows
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://godotengine.org/download/windows/
  source_party: first-party
- name: macOS
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://godotengine.org/download/macos/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: godot-bin
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.godotengine.Godot/blob/master/org.godotengine.Godot.yaml
      source_party: third-party
    paths:
    - value: /app/bin/godot-bin
      role: Exact package manifest installs godot-bin under /app/bin
      source: https://github.com/flathub/org.godotengine.Godot/blob/master/org.godotengine.Godot.yaml
      source_party: third-party
    - value: /app/bin/godot
      role: Flatpak wrapper invoking godot-bin; context only
      source: https://github.com/flathub/org.godotengine.Godot/blob/master/org.godotengine.Godot.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.godotengine.Godot/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'Godot 4.x: arbitrary code execution via .po translation file Plural-Forms header'
  url: https://www.openwall.com/lists/oss-security/2026/10/26/19
  published_utc: '2026-10-26'
  scope_note: Independent researcher report about Godot 4.x translation loading; assess installed engine/export
    version and vendor response before asserting impact on this Flatpak.
---

# Godot Engine

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:godotengine:godot_engine:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Godot+Engine). NVD dictionary names the Godot Engine product family. Compare affected versions and the exact linux package before attributing a vulnerability; the CPE is not a package receipt.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.godotengine.Godot) and [exact package manifest](https://github.com/flathub/org.godotengine.Godot/blob/master/org.godotengine.Godot.yaml) establish the Linux desktop product identity. Godot is an open-source 2D and 3D game engine with a graphical editor, scripting, asset import, and export tooling. The exact ranked item is the community-maintained Linux Flathub package `org.godotengine.Godot`. Flathub marks this build unverified by the upstream Godot team, so its release and patch channel must be assessed separately from official downloads.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.godotengine.Godot`. The [package listing](https://flathub.org/apps/org.godotengine.Godot) and [manifest](https://github.com/flathub/org.godotengine.Godot/blob/master/org.godotengine.Godot.yaml) establish that OS and channel. Other Linux distribution builds may differ. Godot publishes official native Windows and macOS editors. The reviewed executable selector covers only the community Flathub Linux build. The official Windows binary is code-signed, and the macOS build is signed and notarized by Prehensile Tales B.V.; those signatures are not evidence for the community Flatpak.

## Endpoint footprint

The exact manifest declares the app ID and command `godot`, but explicitly installs an `/app/bin/godot` wrapper that executes `/app/bin/godot-bin`. The native process image is thus `godot-bin`; the wrapper is context only. Confirm the Flatpak ref, executable path, and commit, especially when distinguishing an editor from games exported by Godot. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.godotengine.Godot/`; that folder is context rather than an executable indicator.

The official macOS editor is a separate distribution; its current bundle executable path remains a research gap in this Linux package review.

## Network telemetry

Godot can fetch editor assets, templates, plugins, documentation, or source-control remotes according to user actions and project configuration. A packaged game may make unrelated network connections. There is no exclusive Godot engine service endpoint that proves installation.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.godotengine.Godot/blob/master/org.godotengine.Godot.yaml) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The Godot project is governed by the Godot Foundation and a contributor community. The distinct blue robot face is its project icon on the official and Flathub pages. The Flathub build is explicitly community maintained; do not infer official signing or publisher control from the upstream brand.

## Analyst notes

Use the exact Flatpak ID `org.godotengine.Godot` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Game projects, imported assets, editor plugins, and export templates can contain untrusted code or data. The editor can access source repositories and build output; community packaging adds a separate supply-chain review point.

**Questions and evidence to request.** Confirm package origin versus official release, plugin and asset provenance, project repository permissions, export template update cadence, sandbox permissions, code review of GDScript/native extensions, and retention of project artifacts.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-26 through 2026-12-26 UTC and mention this product explicitly; checked 2026-12-26T21:28:01Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-110736](https://nvd.nist.gov/vuln/detail/CVE-2026-110736) | 2026-10-14 | Godot Engine through 4.7.2 has an out-of-bounds read in the optimized translation loader (core/string/optimized_translation.cpp, OptimizedTranslation::get_message). Offsets read from the hash table of a crafted .translation resource are used as indices into the bucket table without bounds validation; only a single sentinel value is rejected. A crafted… | 3.6 (v3.1, LOW) |
| [CVE-2026-110735](https://nvd.nist.gov/vuln/detail/CVE-2026-110735) | 2026-10-14 | Godot Engine through 4.7.2 has a heap out-of-bounds write in the binary resource loader (core/io/resource_format_binary.cpp, ResourceLoaderBinary::get_unicode_string). A string length is read from the resource file into a signed 32-bit integer and compared against the destination buffer size with a signed comparison, which conditionally resizes the… | 2.5 (v3.1, LOW) |
| [CVE-2026-110734](https://nvd.nist.gov/vuln/detail/CVE-2026-110734) | 2026-10-14 | Godot Engine through 4.7.2 has a heap out-of-bounds write in the Radiance HDR (.hdr) image decoder (modules/hdr/image_loader_hdr.cpp). The run-length decoding loop expands RLE instructions read from the file into a buffer sized from the image dimensions, without validating that an instruction's repeat/copy count fits the remaining capacity of the row… | 2.5 (v3.1, LOW) |

## Threat intelligence and security research

- [Godot 4.x: arbitrary code execution via .po translation file Plural-Forms header](https://www.openwall.com/lists/oss-security/2026/10/26/19) — 2026-10-26 UTC. Independent researcher report about Godot 4.x translation loading; assess installed engine/export version and vendor response before asserting impact on this Flatpak.

## Sources

- [Product page](https://godotengine.org/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.godotengine.Godot) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.godotengine.Godot/blob/master/org.godotengine.Godot.yaml) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/godotengine/godot) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Godot 4.x: arbitrary code execution via .po translation file Plural-Forms header](https://www.openwall.com/lists/oss-security/2026/10/26/19) (Third party; product-scoped security research; reviewed 2026-12-26 UTC)
- [Upstream desktop downloads](https://godotengine.org/download/windows/) (First party; Windows and macOS support; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/flathub/org.godotengine.Godot/blob/master/org.godotengine.Godot.yaml) (Third party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
