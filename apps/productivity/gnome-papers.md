---
title: Document Viewer
slug: gnome-papers
category: productivity
summary: GNOME document viewer for PDFs, DjVu, TIFF and comic archives.
vendor: GNOME Project / GNOME Foundation
website: https://apps.gnome.org/Papers/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:12:59Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.Papers
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: papers
      role: Reviewed Flathub launch process
      source: https://gitlab.gnome.org/GNOME/papers/-/blob/51.1/shell/src/meson.build
      source_party: first-party
    paths:
    - value: /app/bin/papers
      role: Reviewed Flathub launch executable image
      source: https://gitlab.gnome.org/GNOME/papers/-/blob/51.1/shell/src/meson.build
      source_party: first-party
    - value: ~/.var/app/org.gnome.Papers/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Document Viewer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Papers). No exact current NVD CPE was returned for the reviewed Document Viewer product search; similar names and dependencies are excluded.

## Application brief

Document Viewer, also called GNOME Papers, renders PDF, DjVu, TIFF and comic-book archives and supports search, annotations, forms and document presentations. It is the modern GNOME fork of Evince, distinct from the older Evince executable and from generic products named Papers. The reviewed org.gnome.Papers Flatpak builds GNOME Papers 51.1 and bundles its document backends, including Poppler and DjVuLibre. First-party shell/src/meson.build copies the Cargo-built papers executable into the bindir, yielding native /app/bin/papers. The sandbox grants read-only home and removable-media access plus GVfs session access, but no direct --share=network. [Official product](https://apps.gnome.org/Papers/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.Papers) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.Papers) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.Papers/blob/master/org.gnome.Papers.json) declares `papers` as its launch command. The Linux process inventory includes `papers`, with executable path `/app/bin/papers`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.Papers/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Papers can open a remote document URI through GNOME GVfs, as its first-party command-line help describes, even though the reviewed sandbox lacks direct --share=network. That transfer may be attributed to GVfs helpers rather than the papers process. There is no fixed publisher cloud endpoint for local viewing. Correlate /app/bin/papers and org.gnome.Papers with document-open events, GVfs URI activity, annotations and print/export actions; a PDF download by itself is not app presence.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.Papers) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The GNOME Project publishes Papers through its community app catalog; the GNOME Foundation supplies legal and organizational support. The Foundation says it was founded in 2000 and is registered in California, United States. GNOME lists maintainers Qiu Wenbo (China) and Markus Göllnitz (Germany), demonstrating that this is an international project. The GNOME app catalog supplies branding and iconography, while the reviewed Linux Flatpak provides no verified code-signing certificate subject. [History source](https://blogs.gnome.org/foundation/2019/11/27/step-up-and-become-a-friend-of-gnome/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.gnome.Papers) (Third party).

## Analyst notes

The exact manifest sets command papers and builds version 51.1. The upstream Meson file installs a Cargo-built papers binary into bindir, supporting /app/bin/papers for this Flatpak. GNOME Papers was forked from Evince in the 2023–24 period, while the 2000 top-line founding year refers specifically to the GNOME Foundation, not to this application. The Foundation is registered in California, US; project maintainers are international. No official exact Papers CPE or product CVE published June 6–December 6, 2026 was verified. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review handling of confidential documents, read-only access to the full home directory and removable media, printing and annotations, external links, and remote URI access through GVfs. Maintain the bundled PDF/DjVu/image parsers and validate the package revision. GNOME Foundation governance and its California registration are publisher context, not an assertion that the Foundation signed this Linux executable. The May 2026 Papers /GoToR issue predates the six-month CVE window; it must not be counted as a newly published CVE for this batch.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:12:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Document Viewer Flathub package and icon](https://flathub.org/apps/org.gnome.Papers) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.Papers/blob/master/org.gnome.Papers.json) (Third party)
- [Product-specific executable mapping](https://gitlab.gnome.org/GNOME/papers/-/blob/51.1/shell/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/org.gnome.Papers) (Third party)
- [Publisher or project history](https://blogs.gnome.org/foundation/2019/11/27/step-up-and-become-a-friend-of-gnome/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Papers) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
