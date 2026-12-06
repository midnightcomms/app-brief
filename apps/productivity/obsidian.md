---
title: Obsidian
slug: obsidian
category: productivity
summary: Local Markdown knowledge-base editor with plugins and optional synchronization.
vendor: Obsidian
website: https://obsidian.md/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:34Z'
supported_os:
- name: Windows
  scope: Official desktop release; Windows paths require independent verification.
  source: https://obsidian.md/download
  source_party: first-party
- name: macOS
  scope: Main Obsidian macOS GUI image reviewed; vendor CLI is a distinct bundled binary.
  source: https://obsidian.md/download
  source_party: first-party
- name: Linux
  scope: Vendor-documented Flatpak installation and reviewed executable.
  source: https://obsidian.md/help/install
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Obsidian
      role: Obsidian macOS GUI image referenced by independent packaging
      source: https://github.com/NixOS/nixpkgs/blob/master/pkgs/by-name/ob/obsidian/package.nix
      source_party: third-party
    paths:
    - value: /Applications/Obsidian.app/Contents/MacOS/Obsidian
      role: Obsidian macOS GUI image referenced by independent packaging
      source: https://github.com/NixOS/nixpkgs/blob/master/pkgs/by-name/ob/obsidian/package.nix
      source_party: third-party
    - value: /Applications/Obsidian.app/Contents/MacOS/obsidian-cli
      role: Optional vendor CLI binary in 1.12.7+; not the GUI process
      source: https://github.com/obsidianmd/obsidian-help/blob/master/en/Extending%20Obsidian/Obsidian%20CLI.md
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: obsidian
      role: Main Linux Flatpak process
      source: https://forum.obsidian.md/t/font-picker-crashes-obsidian/119627
      source_party: third-party
    paths:
    - value: /app/obsidian
      role: Main Linux Flatpak executable image
      source: https://forum.obsidian.md/t/font-picker-crashes-obsidian/119627
      source_party: third-party
recent_research:
- title: 'From Markdown to a Shell: Two RCEs in Obsidian Desktop'
  url: https://codeant.ai/security-research/from-markdown-to-a-shell-obsidian-desktop-rce
  published_utc: '2026-10-12'
  scope_note: Researchers describe Slides and MathJax attack chains requiring a crafted
    local note and user action.
---

# Obsidian

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=obsidian). An exact current NVD CPE for the Obsidian Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

Obsidian stores linked Markdown notes in local vault directories and renders previews, embeds, and plugin content in its desktop app. Users may add community plugins and enable optional Sync and Publish services. The local-first design does not prevent secrets or business records from appearing in vault files. [Official product](https://obsidian.md/) (First party); [Flathub package](https://flathub.org/apps/md.obsidian.Obsidian) (Third party).

## Operating system support

- **Windows:** Official desktop release; Windows paths require independent verification. [Vendor source](https://obsidian.md/download) (first-party).
- **macOS:** Main Obsidian macOS GUI image reviewed; vendor CLI is a distinct bundled binary. [Source](https://github.com/NixOS/nixpkgs/blob/master/pkgs/by-name/ob/obsidian/package.nix) (Third party).
- **Linux:** Vendor-documented Flatpak installation and reviewed executable. [Vendor source](https://obsidian.md/help/install) (first-party).

## Endpoint footprint

The [NixOS macOS package recipe](https://github.com/NixOS/nixpkgs/blob/master/pkgs/by-name/ob/obsidian/package.nix) wraps the bundled `Obsidian` GUI executable, and the [Homebrew cask](https://formulae.brew.sh/cask/obsidian) places `Obsidian.app` in `/Applications`. The vendor [CLI documentation](https://github.com/obsidianmd/obsidian-help/blob/master/en/Extending%20Obsidian/Obsidian%20CLI.md) separately identifies `obsidian-cli` under that bundle for 1.12.7 and later; its `/usr/local/bin/obsidian` symlink is optional and is not the GUI process. The GUI image is a presence lead, while CLI activity needs its own review.

The vendor installation guide documents the `md.obsidian.Obsidian` Flatpak ID. A November 2026 troubleshooting report in the vendor forum records `Executable: /app/obsidian` in that Flatpak context. The profile targets the Linux image `obsidian`; vault paths are user-selected and cannot be represented by a single universal directory. The reviewed Linux process is `obsidian` and its executable path is `/app/obsidian`. [Endpoint evidence](https://forum.obsidian.md/t/font-picker-crashes-obsidian/119627) (Third party). This Linux Flatpak evidence does not establish a Windows executable.

## Network telemetry

An offline vault may generate little application traffic. Sync, Publish, community plugin retrieval, and embedded web content introduce separate destinations. Do not infer cloud upload from an `obsidian` process hit; inspect enabled services, plugin set, account configuration, and actual connection telemetry.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **Obsidian** from the [store listing](https://flathub.org/apps/md.obsidian.Obsidian) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

Obsidian says Erica Xu started the product in 2020. Its terms identify Dynalist Inc. as the legal company and say the service is operated from Canada. The current product icon and typography are displayed on the official download site and in the verified Flathub listing.

## Analyst notes

Two October 2026 advisories concern malicious Markdown content reaching a Node-enabled renderer. Validate the installed version and relevant plugin behavior when imported notes, presentations, or MathJax links are involved. The process search alone does not indicate exploitation. Detection inputs now include the separately sourced Linux and macOS GUI images; the macOS CLI binary is context only. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** Vaults may contain credentials, internal research, or regulated records; community plugins execute with access to those files. Request an approved plugin policy, vault encryption and backup plan, Sync/Publish decision, data residency and deletion terms, patch cadence, and incident notification contact.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-05 through 2026-12-05 UTC and mention this product explicitly; checked 2026-12-05T22:59:43Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-104078](https://nvd.nist.gov/vuln/detail/CVE-2026-104078) | 2026-10-08 | Obsidian Desktop before 1.14.0 can execute code through a MathJax Safe URL filter bypass when a user clicks a crafted equation link. | 8.4 (v4.0, HIGH) |
| [CVE-2026-104077](https://nvd.nist.gov/vuln/detail/CVE-2026-104077) | 2026-10-08 | Obsidian Desktop before 1.14.0 can execute code from crafted Markdown through Slides background iframe handling when a presentation is started. | 8.5 (v4.0, HIGH) |

## Threat intelligence and security research

- [From Markdown to a Shell: Two RCEs in Obsidian Desktop](https://codeant.ai/security-research/from-markdown-to-a-shell-obsidian-desktop-rce) (2026-10-12 UTC; third-party): Researchers describe Slides and MathJax attack chains requiring a crafted local note and user action.

## Sources

- [Obsidian official site](https://obsidian.md/) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/md.obsidian.Obsidian) (Third party)
- [Product and executable evidence](https://forum.obsidian.md/t/font-picker-crashes-obsidian/119627) (Third party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=obsidian) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
- [Obsidian about and product launch](https://obsidian.md/about) (First party)
- [Obsidian legal company and country](https://obsidian.md/terms) (First party)
