---
title: Text Editor
slug: gnome-text-editor
category: productivity
summary: GNOME desktop text editor with syntax highlighting, drafts and session restoration.
vendor: The GNOME Project
website: https://apps.gnome.org/TextEditor/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:37:50Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.TextEditor
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-text-editor
      role: Reviewed Flathub launch process
      source: https://github.com/GNOME/gnome-text-editor/blob/main/src/meson.build
      source_party: first-party
    paths:
    - value: /app/bin/gnome-text-editor
      role: Reviewed Flathub launch executable image
      source: https://github.com/GNOME/gnome-text-editor/blob/main/src/meson.build
      source_party: first-party
      detect: true
    - value: ~/.var/app/org.gnome.TextEditor/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Text Editor

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Text+Editor). No exact current NVD CPE was returned for the reviewed Text Editor product search; similar names and dependencies are excluded.

## Application brief

GNOME Text Editor is a C/GTK 4 and libadwaita editor for plain text and source files. It uses GtkSourceView for syntax highlighting and editor functions, libspelling for spelling support, and the EditorConfig C library in the reviewed 51.0 Flatpak source. Its UI supports search and replace, drafts and reopening recent work. The Flathub org.gnome.TextEditor manifest sets gnome-text-editor as the launch command and builds the upstream Meson module; upstream src/meson.build installs a native executable with that exact name. Under the Flatpak /app prefix the executable is /app/bin/gnome-text-editor. The generic name Text Editor on a desktop is insufficient to identify this product; correlate the Flatpak app ID and executable path. [Official product](https://apps.gnome.org/TextEditor/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.TextEditor) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.TextEditor) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.TextEditor/blob/master/org.gnome.TextEditor.json) declares `gnome-text-editor` as its launch command. The Linux process inventory includes `gnome-text-editor`, with executable path `/app/bin/gnome-text-editor`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.TextEditor/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak manifest does not grant --share=network. It grants host filesystem access and GVfs integration, so documents opened through host or GVfs mounts can reflect remote storage or network activity through another process. No fixed first-party telemetry, update, cloud-sync or service domain was established for the editor. Treat a remote file path or a GVfs event as file-access context, not an application-specific network indicator; associate it with the Flatpak ID and /app/bin/gnome-text-editor process.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.TextEditor) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

GNOME is a globally developed open-source desktop project started in 1997 by Mexican founders Miguel de Icaza and Federico Mena. GNOME lists Text Editor as an app and Christian Hergert as its maintainer. The app catalog shows GNOME Text Editor iconography and screenshot previews; its publisher identity is project-level, not a separately incorporated editor company. A Flathub package origin does not supply a cryptographic certificate subject. [History source](https://www.gnome.org/about/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.gnome.TextEditor) (Third party).

## Analyst notes

Exact chart identity is org.gnome.TextEditor, a Linux desktop Flatpak. The manifest builds gnome-text-editor 51.0 and names gnome-text-editor as the command. Upstream src/meson.build creates and installs the same native executable, yielding /app/bin/gnome-text-editor under Flatpak prefix /app. The manifest gives host filesystem and GVfs access but omits a direct network share. GNOME project origin 1997/Mexico is publisher-community context, not this application’s initial release date or GNOME Foundation incorporation date. The GNOME app catalog identifies Christian Hergert as maintainer and supplies the application icon; no certificate signer for this Flatpak was verified. Exact GNOME Text Editor CPE/CVE and product-story searches on 2026-12-06 did not establish a six-month product finding; generic gedit and GTK issues were excluded. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** The Flatpak grants --filesystem=host, a broad local-file permission for an editor. Review whether users can open and save secrets, source code, configuration and regulated documents, and whether autosaved drafts and session state meet retention and endpoint backup policies. Untrusted files and editor dependencies still need normal package patching; libspelling and EditorConfig are separate components whose vulnerabilities must not be labeled as GNOME Text Editor CVEs without affected-build evidence. Validate the actual Flatpak origin and revision, and avoid equating GNOME branding with a binary-signing certificate.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:37:50Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Text Editor Flathub package and icon](https://flathub.org/apps/org.gnome.TextEditor) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.TextEditor/blob/master/org.gnome.TextEditor.json) (Third party)
- [Product-specific executable mapping](https://github.com/GNOME/gnome-text-editor/blob/main/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://apps.gnome.org/TextEditor/) (First party)
- [Publisher or project history](https://www.gnome.org/about/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Text+Editor) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
