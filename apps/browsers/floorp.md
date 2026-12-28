---
title: Floorp
slug: floorp
category: browsers
summary: Firefox-derived desktop browser with workspaces, customization and optional sync.
vendor: Ablaze
website: https://floorp.app/
chart_aliases:
- source_type: linux
  source_id: one.ablaze.floorp
  name: Floorp
  identity_source: https://flathub.org/apps/one.ablaze.floorp
  corroboration_source: https://github.com/flathub/one.ablaze.floorp/blob/master/one.ablaze.floorp.yml
  scope_note: Exact Flathub one.ablaze.floorp Linux desktop package; no other distribution is implied by these endpoint
    selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact one.ablaze.floorp Flathub desktop Flatpak. Other Linux distribution builds can have different paths.
  source: https://flathub.org/apps/one.ablaze.floorp
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://floorp.app/en/download
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://floorp.app/en/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: floorp
      role: Native browser executable invoked by Flatpak launcher
      source: https://github.com/flathub/one.ablaze.floorp/blob/master/src/floorp.sh
      source_party: first-party
    paths:
    - value: /app/lib/floorp/floorp
      role: Native browser executable called by floorp.sh
      source: https://github.com/flathub/one.ablaze.floorp/blob/master/src/floorp.sh
      source_party: first-party
    - value: /app/bin/floorp
      role: Flatpak launcher wrapper; context only
      source: https://github.com/flathub/one.ablaze.floorp/blob/master/src/floorp.sh
      source_party: first-party
      detect: false
    - value: ~/.var/app/one.ablaze.floorp/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Floorp 12.21.6 security update
  url: https://github.com/Floorp-Projects/Floorp/releases/tag/v12.21.6
  published_utc: '2026-12-17'
  scope_note: Vendor release notes state Firefox 162.0.1 update and fix for CVE-2026-151049 across desktop builds;
    package version must be checked before applicability.
---

# Floorp

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Floorp). The reviewed NVD search returned no exact current CPE for Floorp scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/one.ablaze.floorp) identifies `one.ablaze.floorp` as a Linux desktop package. [Its package manifest](https://github.com/flathub/one.ablaze.floorp/blob/master/one.ablaze.floorp.yml) supplies the executable build and launch scope. Floorp is a Firefox-derived browser with configurable interface layouts, workspaces and container-oriented browsing. The ranked Linux package installs upstream Floorp tarball contents under `/app/lib/floorp`, then starts the native browser through a small Flatpak wrapper.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**, **macOS**. This card's endpoint selectors cover only the Linux Flathub package `one.ablaze.floorp`. Floorp publishes Windows, macOS and Linux builds. Only the Linux Flatpak native image is mapped here; Windows and macOS process/path/signing inventories remain separate research gaps.

## Endpoint footprint

The manifest expands the upstream Linux tarball into `/app/lib` and installs `floorp.sh` as `/app/bin/floorp`. The reviewed wrapper executes `/app/lib/floorp/floorp --name one.ablaze.floorp`, making the native `/app/lib/floorp/floorp` image the preferred process path. Browser child processes may share the executable but have different command lines.

Reviewed Linux process or launch evidence: `floorp`. Reviewed package paths: `/app/lib/floorp/floorp`, `/app/bin/floorp`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/one.ablaze.floorp/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

As a full browser, Floorp can connect to arbitrary sites visited by the user and to update, extension, search or sync services according to configuration. A `floorp` process and exact Flatpak ref are better installation evidence than any one network destination.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/one.ablaze.floorp/blob/master/one.ablaze.floorp.yml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

Ablaze publishes Floorp and the official platform download page; Flathub marks ownership of `one.ablaze.floorp` verified through the publisher domain. The stylized browser icon is displayed in the store metadata. The [Flathub listing](https://flathub.org/apps/one.ablaze.floorp) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Browser profiles can hold credentials, history, downloads and extensions. A Firefox-derived browser must receive upstream security fixes promptly; browser extensions and sync add separate data-handling paths.

**Questions and evidence to request.** Collect browser and extension policy, update SLA and security-patch provenance, sync and telemetry configuration, profile storage/backup, allowed default search engine, and requirements for Windows/macOS signing review.

## CVEs published in the past six months

**Vendor-confirmed inherited-component CVEs: at least 1.** These NVD CVEs were published from 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. The publisher's linked release notes document fixes in this application, while NVD names the shared component rather than mapping the CVEs to this product. Verify the affected application and component versions before treating an installed build as vulnerable. This is a minimum observed list, not an exhaustive product CVE count.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-151049](https://nvd.nist.gov/vuln/detail/CVE-2026-151049) | 2026-12-15 | Invalid pointer in the Layout: Generated Content, Lists, and Counters component. This vulnerability was fixed in Firefox 162.0.1. [Vendor confirmation](https://blog.floorp.app/en/release/12.21.6/) | 8.8 (v3.1, HIGH) |

## Threat intelligence and security research

[Floorp 12.21.6 release notes](https://github.com/Floorp-Projects/Floorp/releases/tag/v12.21.6) describe a December 2026 browser security update carrying the upstream Firefox fix for CVE-2026-151049. Verify the installed Flatpak version before applying that version-scoped advisory to a host.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/one.ablaze.floorp) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/one.ablaze.floorp/blob/master/one.ablaze.floorp.yml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/flathub/one.ablaze.floorp/blob/master/src/floorp.sh) (Third party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://floorp.app/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://floorp.app/en/download) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Upstream macOS availability](https://floorp.app/en/download) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Upstream desktop downloads](https://floorp.app/en/download) (First party; Windows, macOS and Linux release channels; reviewed 2026-12-28 UTC)
- [Floorp 12.21.6 release](https://github.com/Floorp-Projects/Floorp/releases/tag/v12.21.6) (First party; dated security-update statement; reviewed 2026-12-28 UTC)
