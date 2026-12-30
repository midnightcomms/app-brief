---
title: OpenShot Video Editor
slug: openshot-video-editor
category: media
summary: Open-source desktop video editor with local project files, multitrack timelines, effects, and media export.
vendor: OpenShot Studios, LLC
website: https://www.openshot.org/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:53:48Z'
supported_os:
- name: Windows
  scope: Publisher desktop installer; no Windows process or install path was reviewed for this Linux Flatpak chart identity.
  source: https://www.openshot.org/about/
  source_party: first-party
- name: macOS
  scope: Publisher desktop installer; no Mac bundle or executable was reviewed for this Linux Flatpak chart identity.
  source: https://www.openshot.org/about/
  source_party: first-party
- name: Linux
  scope: Exact Flathub desktop package org.openshot.OpenShot; the publisher also distributes an AppImage with a different installation footprint.
  source: https://flathub.org/apps/org.openshot.OpenShot
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: openshot-qt
      role: Main editor command declared by the exact Flathub manifest
      source: https://github.com/flathub/org.openshot.OpenShot/blob/master/org.openshot.OpenShot.yaml
      source_party: third-party
    paths:
    - value: /app/bin/openshot-qt
      role: Flatpak sandbox entry point derived from the manifest command and upstream setup.py install into /app
      source: https://github.com/flathub/org.openshot.OpenShot/blob/master/org.openshot.OpenShot.yaml
      source_party: third-party
recent_research:
- title: OpenShot Video Editor through 4.1.1 Deserialization via Legacy Project Import
  url: https://www.vulncheck.com/advisories/openshot-video-editor-through-4.1.1-deserialization-via-legacy-project-import
  published_utc: '2026-11-22'
  scope_note: CNA advisory covers openshot-qt through 4.1.1; the currently reviewed Flathub manifest sources 4.3.0, but an installed revision must be checked.
---

# OpenShot Video Editor

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenShot). No exact OpenShot Video Editor CPE was established; the product-specific CVE is recorded from the CNA record.

## Application brief

[OpenShot](https://www.openshot.org/) is a local, multitrack video editor. It imports video, audio, and still images, then applies keyframes, compositing, transitions, captions, effects, and rendering to export media. Its interface is Python and PyQt; the backend uses libopenshot and FFmpeg, according to the [publisher's technical overview](https://www.openshot.org/about/). The chart identity here is the [Flathub `org.openshot.OpenShot` package](https://flathub.org/apps/org.openshot.OpenShot). The publisher's AppImage and Windows and macOS installers are separate channels.

## Operating system support

The [publisher lists Linux, Windows, and macOS](https://www.openshot.org/about/). The executable and path indicators below are scoped to the Linux Flatpak. Do not carry them over to the publisher's other installers without observing those packages.

## Endpoint footprint

The exact [Flathub build manifest](https://github.com/flathub/org.openshot.OpenShot/blob/master/org.openshot.OpenShot.yaml) declares `org.openshot.OpenShot` and `command: openshot-qt`, then installs the editor using `setup.py install --prefix=/app --root=/`. The expected sandbox entry point is `/app/bin/openshot-qt`; the launcher can also invoke QtWebEngineProcess and host Flatpak helpers. Confirm the installed Flatpak ID, remote, commit, observed image path, and editor version before attributing a generic `openshot-qt` process to this package.

The macOS edition has a separate installation channel. A current Mac executable image and path were not established in this review, so the generated endpoint detections do not assert macOS presence.

## Network telemetry

The reviewed manifest permits network access and broad host filesystem access. Those permissions alone do not show recurring network traffic or a unique vendor destination. Imported media, updates, export destinations, and plugins can produce different connections. No domain is promoted as an installation indicator; correlate process-linked network events with the user's editing workflow.

## Signing certificates

No current product-specific Linux executable certificate or signer was observed. The Flathub package ID and repository commit establish package context rather than a leaf code-signing identity. Preserve the installed Flatpak remote and commit when assessing provenance.

## Company and iconography

The [publisher identifies OpenShot Studios, LLC](https://www.openshot.org/company/) as a Texas, United States company founded in **2012**. Its [project history](https://www.openshot.org/about/) distinguishes the original OpenShot project, created by Jonathan Thomas in August 2008. The OpenShot website and Flathub listing carry the publisher's editor branding; an icon match alone does not establish a process identity.

## Analyst notes

The editor reads project files and media supplied by users, making project-file provenance important. [CVE-2026-134704](https://www.vulncheck.com/advisories/openshot-video-editor-through-4.1.1-deserialization-via-legacy-project-import) describes code execution when affected builds open a crafted project. The currently reviewed Flathub manifest sources 4.3.0, beyond the advisory's affected range, but endpoints can retain older revisions. Validate the installed version rather than infer exposure from the chart record.

## TPRM intake considerations

**Potential risk.** Editors may process confidential footage, recordings, and project files, while the Flatpak package requests broad host filesystem access. Untrusted media and project files present parsing risk. The editor's use of FFmpeg, Qt, and other dependencies makes component updates and package provenance relevant.

**Questions and evidence to request.** Confirm the approved distribution channel and update owner, current editor and dependency versions, Flatpak remote and commit, access to local footage, network and export destinations, project-file intake controls, patch timelines, and handling of cached or temporary media when a user leaves the organization.

## CVEs published in the past six months

**CNA advisory CVEs: at least 1.** The linked CNA advisories assign these CVE IDs in the 2026-06-29 through 2026-12-29 UTC publication window; checked 2026-12-29T23:39:01Z. NVD indexed 1 of 1 at review time. Scores and fixed versions come from the linked CNA advisories. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-134704](https://www.vulncheck.com/advisories/openshot-video-editor-through-4.1.1-deserialization-via-legacy-project-import) | 2026-11-22 | Unsafe deserialization of a crafted legacy project file can run code as the user in OpenShot Video Editor through 4.1.1. [CNA advisory](https://www.vulncheck.com/advisories/openshot-video-editor-through-4.1.1-deserialization-via-legacy-project-import) | 8.5 (v4.0, HIGH) |

## Threat intelligence and security research

- [OpenShot Video Editor through 4.1.1 Deserialization via Legacy Project Import](https://www.vulncheck.com/advisories/openshot-video-editor-through-4.1.1-deserialization-via-legacy-project-import) (VulnCheck CNA, 2026-11-22). A crafted legacy project file can trigger unsafe deserialization in affected editors; the reviewed Flathub manifest currently sources 4.3.0.

## Sources

- [OpenShot about and project history](https://www.openshot.org/about/) (First party; product, OS support, technical architecture, project start)
- [OpenShot company](https://www.openshot.org/company/) (First party; publisher, founding year, origin country)
- [Flathub product listing](https://flathub.org/apps/org.openshot.OpenShot) (Third party; exact chart identity)
- [Flathub build manifest](https://github.com/flathub/org.openshot.OpenShot/blob/master/org.openshot.OpenShot.yaml) (Third party; command, build, permissions, current source version)
- [CVEProject CVE-2026-134704 record](https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/134xxx/CVE-2026-134704.json) (Third party; CNA date, score, affected versions)
- [Debian security tracker](https://security-tracker.debian.org/tracker/CVE-2026-134704) (Third party; independent product and version assessment)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenShot) (Third party; reviewed 2026-12-29 UTC)
