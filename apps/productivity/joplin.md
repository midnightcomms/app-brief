---
title: Joplin
slug: joplin
category: productivity
summary: open source note taking and to-do application
vendor: laurent22
website: https://joplinapp.org/
chart_aliases:
- source_type: linux
  source_id: net.cozic.joplin_desktop
  name: Joplin
  identity_source: https://flathub.org/apps/net.cozic.joplin_desktop
  corroboration_source: https://github.com/flathub/net.cozic.joplin_desktop/blob/master/net.cozic.joplin_desktop.yml
  scope_note: Exact ranked Flathub net.cozic.joplin_desktop Linux desktop package; other channels need
    separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact net.cozic.joplin_desktop Flathub desktop Flatpak; other distribution builds may use different
    executable paths.
  source: https://flathub.org/apps/net.cozic.joplin_desktop
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://joplinapp.org/help/install/
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://joplinapp.org/help/install/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: joplin
      role: Exact package launch command; verify the Flatpak ref with process telemetry
      source: https://github.com/flathub/net.cozic.joplin_desktop/blob/master/net.cozic.joplin_desktop.yml
      source_party: third-party
    paths:
    - value: /app/joplin-desktop/joplin
      role: Exact installed executable path for this Flatpak
      source: https://github.com/flathub/net.cozic.joplin_desktop/blob/master/net.cozic.joplin_desktop.yml
      source_party: third-party
    - value: /app/bin/joplin-desktop
      role: Package launcher or supporting launch script; context only
      source: https://github.com/flathub/net.cozic.joplin_desktop/blob/master/net.cozic.joplin_desktop.yml
      source_party: third-party
      detect: false
recent_research:
- title: Joplin desktop Windows auto-updater accepts signed installer from any publisher because app-update.yml
    has no publisherName
  url: https://github.com/laurent22/joplin/security/advisories/GHSA-9wp7-hr9m-3273
  published_utc: '2026-09-09'
  scope_note: Vendor advisory for Joplin Desktop Windows releases through 3.6.14, patched in 3.7.2; this
    Windows update issue is not a Linux Flatpak finding.
---

# Joplin

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:joplin_project:joplin:*:*:*:*:*:*:*:*`, `cpe:2.3:a:joplinapp:joplin:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Joplin). NVD records Joplin under joplin_project and joplinapp publisher labels. The application family spans releases and channels; compare exact desktop package version and affected component.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/net.cozic.joplin_desktop) and [package manifest](https://github.com/flathub/net.cozic.joplin_desktop/blob/master/net.cozic.joplin_desktop.yml) establish the ranked Linux desktop identity. Joplin is a Markdown note and to-do application with notebooks, attachments, import/export, plugins, and optional synchronization. The Flatpak builds an Electron desktop distribution, copies it into /app/joplin-desktop, and installs a launcher that executes the native joplin program.

## Operating system support

This card covers Linux through the exact Flathub desktop package net.cozic.joplin_desktop. The [publisher platform page](https://joplinapp.org/help/install/) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The manifest copies the unpacked Electron distribution to /app/joplin-desktop, renames its app binary to joplin, and installs /app/bin/joplin-desktop as a generated script that executes zypak-wrapper /app/joplin-desktop/joplin. The native-image selector is joplin in that exact package path. Confirm the Flatpak ref, installation scope, remote, commit, and process lineage. A process hit is a presence lead, not proof of authorization.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Sync traffic depends on the configured Joplin service or user-selected storage endpoint. Correlate process, sync configuration, and account activity; a generic cloud destination is not an installation indicator.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The [Windows update advisory](https://github.com/laurent22/joplin/security/advisories/GHSA-9wp7-hr9m-3273) identifies the Windows Authenticode subject as CN=Joplin, O=Joplin, L=Nancy, C=FR; that does not establish signing for this Linux Flatpak. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/net.cozic.joplin_desktop) attributes this package to laurent22. The [listed application icon](https://dl.flathub.org/media/net/cozic/joplin_desktop/16a38c41f2f235230c729682e4801b53/icons/128x128/net.cozic.joplin_desktop.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The incorporated entity, founding year, and origin country were not independently established in this package review.

## Analyst notes

Use the exact Flatpak ID net.cozic.joplin_desktop with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Notes can contain company data and sync to external storage. Plugins and imported content add third-party code and file-handling considerations.

**Questions and evidence to request.** What data classes may be stored? Is synchronization enabled and to which service? Are plugins approved, backups governed, and account recovery documented? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**Verified NVD product mentions: at least 7.** These CVEs were published from 2026-06-28 through 2026-12-28 UTC and mention this product explicitly; checked 2026-12-28T14:02:43Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-105784](https://nvd.nist.gov/vuln/detail/CVE-2026-105784) | 2026-10-06 | Joplin is an open source note-taking and to-do application that organises notes and lists into notebooks. Prior to 3.7.13, selecting a note containing a jsoncanvas fence causes the whiteboard text and file-node components in packages/app-desktop/gui/NoteEditor/NoteBody/WhiteboardEditor/nodes/TextNode.tsx and… | 4.6 (v3.1, MEDIUM) |
| [CVE-2026-105783](https://nvd.nist.gov/vuln/detail/CVE-2026-105783) | 2026-10-06 | Joplin is an open source note-taking and to-do application that organises notes and lists into notebooks. Prior to 3.7.13, when Joplin Desktop is running with the opt-in Web Clipper server enabled, the server in packages/lib/ClipperServer.ts sends Access-Control-Allow-Origin: * and allows an arbitrary website to call POST /auth and GET /auth/check… | 8.0 (v3.1, HIGH) |
| [CVE-2026-55105](https://nvd.nist.gov/vuln/detail/CVE-2026-55105) | 2026-09-21 | Joplin is an open source note-taking and to-do application that organises notes and lists into notebooks. Prior to 3.6.15 and 3.7.2, packages/renderer/MdToHtml/rules/fountain.ts passes HTML generated by the vendored fountain.js renderer into note output without sanitizing it. A malicious Fountain code block can therefore execute script when Fountain… | 7.7 (v3.1, HIGH) |
| [CVE-2026-49453](https://nvd.nist.gov/vuln/detail/CVE-2026-49453) | 2026-09-21 | Joplin is an open source note-taking and to-do application that organises notes and lists into notebooks. Prior to 3.6.15 and 3.7.2, Joplin accepts synchronized resource metadata whose id or file_extension contains parent-directory or path-separator characters. BaseItem.unserialize() stores the unvalidated fields, resourceFilename() concatenates them… | 7.0 (v3.1, HIGH) |
| [CVE-2026-49450](https://nvd.nist.gov/vuln/detail/CVE-2026-49450) | 2026-09-21 | Joplin is an open source note-taking and to-do application that organises notes and lists into notebooks. Prior to 3.7.2, Joplin Desktop for Windows omits publisherName from packages/app-desktop/package.json, so the generated app-update.yml causes NsisUpdater.verifySignature() to skip comparison of a downloaded update's Authenticode signer with Joplin's… | 7.1 (v3.1, HIGH) |
| [CVE-2026-49449](https://nvd.nist.gov/vuln/detail/CVE-2026-49449) | 2026-09-21 | Joplin is an open source note-taking and to-do application that organises notes and lists into notebooks. From 1.4.0 until 3.7.2, packages/renderer/MdToHtml/rules/katex.ts enables KaTeX's trust option for note content, allowing a note author to place a \\href URL into rendered output without passing Joplin's normal URL allowlist. On Windows, clicking a… | 2.5 (v3.1, LOW) |
| [CVE-2026-46650](https://nvd.nist.gov/vuln/detail/CVE-2026-46650) | 2026-09-21 | Joplin is an open source note-taking and to-do application that organises notes and lists into notebooks. Prior to 3.7.2, isAcceptedUrl() in packages/renderer/htmlUtils.ts uses an unanchored regular expression for internal resource URLs, allowing a javascript: URL containing a matching 32-character path fragment to pass validation and be emitted into an… | 4.4 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [Joplin desktop Windows auto-updater accepts signed installer from any publisher because app-update.yml has no publisherName](https://github.com/laurent22/joplin/security/advisories/GHSA-9wp7-hr9m-3273) (2026-09-09; first party). Vendor advisory for Joplin Desktop Windows releases through 3.6.14, patched in 3.7.2; this Windows update issue is not a Linux Flatpak finding.

## Sources

- [Product or publisher homepage](https://joplinapp.org/) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/net.cozic.joplin_desktop) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/net.cozic.joplin_desktop/blob/master/net.cozic.joplin_desktop.yml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://joplinapp.org/help/install/) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
- [Product security research: Joplin desktop Windows auto-updater accepts signed installer from any publisher because app-update.yml has no publisherName](https://github.com/laurent22/joplin/security/advisories/GHSA-9wp7-hr9m-3273) (First party; scoped security finding; reviewed 2026-12-28 UTC)
