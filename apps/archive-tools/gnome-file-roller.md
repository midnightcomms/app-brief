---
title: File Roller
slug: gnome-file-roller
category: archive-tools
summary: GNOME archive manager for browsing, creating, and extracting compressed files.
vendor: GNOME / Paolo Bacchilega
website: https://gitlab.gnome.org/GNOME/file-roller
chart_aliases:
- source_type: linux
  source_id: org.gnome.FileRoller
  name: File Roller
  identity_source: https://flathub.org/apps/org.gnome.FileRoller
  corroboration_source: https://github.com/GNOME/file-roller/blob/master/src/meson.build
  scope_note: Exact stable Flathub org.gnome.FileRoller package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.FileRoller Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.gnome.FileRoller
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: file-roller
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.gnome.FileRoller/blob/master/org.gnome.FileRoller.json
      source_party: third-party
    paths:
    - value: /app/bin/file-roller
      role: Upstream Meson builds and installs file-roller to bindir
      source: https://github.com/GNOME/file-roller/blob/master/src/meson.build
      source_party: first-party
    - value: ~/.var/app/org.gnome.FileRoller/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'CVE-2026-78322: File Roller stack buffer overflow in 7z and RAR handlers'
  url: https://access.redhat.com/security/cve/cve-2026-78322
  published_utc: '2026-08-25'
  scope_note: Red Hat advisory for File Roller; crafted archive causes a crash when opened or extracted. Verify
    the Flathub revision and upstream fix before marking this package affected.
---

# File Roller

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:file_roller_project:file_roller:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=File+Roller). NVD dictionary names the File Roller product family. Compare affected versions and the exact linux package before attributing a vulnerability; the CPE is not a package receipt.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.gnome.FileRoller) and [exact package manifest](https://github.com/flathub/org.gnome.FileRoller/blob/master/org.gnome.FileRoller.json) establish the Linux desktop product identity. File Roller is GNOME’s archive manager. It opens, creates, modifies, and extracts archives such as ZIP, tar, and 7z through format-specific helpers. The exact chart item is the `org.gnome.FileRoller` Linux Flatpak. The archive helper tools shipped inside or invoked by the package are separate components and cannot identify the GUI by themselves.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.gnome.FileRoller`. The [package listing](https://flathub.org/apps/org.gnome.FileRoller) and [manifest](https://github.com/flathub/org.gnome.FileRoller/blob/master/org.gnome.FileRoller.json) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The exact manifest declares `org.gnome.FileRoller` and launch command `file-roller`. Upstream Meson installs the `file-roller` executable, yielding `/app/bin/file-roller` in this Flatpak. The package can invoke 7z and other format handlers; those generic helpers are not generated as product-specific selectors. Verify the Flatpak ref and image path before using this relatively generic process name. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.gnome.FileRoller/`; that folder is context rather than an executable indicator.

## Network telemetry

Archive handling is usually local. The manifest grants access to user files and bundles format handlers but does not establish an exclusive vendor endpoint. Archive files may be downloaded by a browser or synced by a separate client; attribute network activity to that process rather than File Roller from the archive filename.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.gnome.FileRoller/blob/master/org.gnome.FileRoller.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

GNOME lists File Roller as part of its desktop software and the Flathub page credits Paolo Bacchilega. The application’s archive/file-cabinet icon is visible in the listing. No separately incorporated File Roller vendor, founding date, or country was verified.

## Analyst notes

Use the exact Flatpak ID `org.gnome.FileRoller` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Untrusted archives can exploit parsing or extraction faults, or overwrite files when extraction destinations are chosen poorly. Access to user files makes malicious or malformed archives relevant to sensitive endpoints.

**Questions and evidence to request.** Document trusted archive sources, supported formats, extraction destination controls, handler dependency patching, Flatpak channel, update owner, user guidance for suspicious archives, and response procedure for crafted-file exploitation.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-26 through 2026-12-26 UTC and mention this product explicitly; checked 2026-12-26T21:28:01Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-78322](https://nvd.nist.gov/vuln/detail/CVE-2026-78322) | 2026-08-25 | A flaw was found in file-roller. When opening or extracting a malicious 7z or RAR archive containing a file entry with an excessively long path, file-roller's progress-line parsing copies the path into a fixed-size stack buffer using an unbounded string copy. This can trigger a stack buffer overflow and cause file-roller to terminate, resulting in a… | 6.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [CVE-2026-78322: File Roller stack buffer overflow in 7z and RAR handlers](https://access.redhat.com/security/cve/cve-2026-78322) — 2026-08-25 UTC. Red Hat advisory for File Roller; crafted archive causes a crash when opened or extracted. Verify the Flathub revision and upstream fix before marking this package affected.

## Sources

- [Product page](https://gitlab.gnome.org/GNOME/file-roller) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.gnome.FileRoller) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.gnome.FileRoller/blob/master/org.gnome.FileRoller.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/GNOME/file-roller/blob/master/src/meson.build) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [CVE-2026-78322: File Roller stack buffer overflow in 7z and RAR handlers](https://access.redhat.com/security/cve/cve-2026-78322) (Third party; product-scoped security research; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/GNOME/file-roller/blob/master/src/meson.build) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
