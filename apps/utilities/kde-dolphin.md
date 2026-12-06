---
title: Dolphin
slug: kde-dolphin
category: utilities
summary: KDE file manager for local files, removable drives, and remote locations.
vendor: KDE community / KDE e.V.
website: https://apps.kde.org/dolphin/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:28:18Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://apps.kde.org/dolphin/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.kde.dolphin
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: dolphin-bin
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.kde.dolphin/blob/master/run_dolphin.sh
      source_party: third-party
    - source_party: third-party
      value: kbuildsycoca6
      role: First-run KDE service cache helper invoked by the launcher; shared KDE image, context
        only
      source: https://github.com/flathub/org.kde.dolphin/blob/master/run_dolphin.sh
      detect: false
    paths:
    - value: /app/bin/dolphin-bin
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.kde.dolphin/blob/master/run_dolphin.sh
      source_party: third-party
      detect: true
    - source_party: third-party
      value: /app/bin/dolphin
      role: Flatpak shell wrapper; not the native Dolphin process image
      source: https://github.com/flathub/org.kde.dolphin/blob/master/org.kde.dolphin.json
      detect: false
    - value: ~/.var/app/org.kde.dolphin/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: KDE Dolphin 24.08.0 through 26.08.2 OS Command Injection via Crafted Folder Name
  url: https://www.vulncheck.com/advisories/kde-dolphin-24.08.0-through-26.08.2-os-command-injection-via-crafted-folder-name
  published_utc: '2026-10-13'
  scope_note: Third-party CNA advisory for CVE-2026-110236. User interaction with a crafted directory
    name can execute commands. Reviewed Flatpak source pins 26.08.3, newer than affected range;
    validate installed revision.
---

# Dolphin

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KDE+Dolphin). No exact current NVD CPE was returned for the reviewed Dolphin product search; similar names and dependencies are excluded. The exact KDE Dolphin NVD CPE keyword query returned zero records. Do not substitute Dolphin Emulator CPEs, generic KDE framework CPEs, or speculative guessed CPEs.

## Application brief

Dolphin is KDE's file manager for browsing and changing local and removable filesystems, with tabbed/split views, custom actions, an embedded terminal, KIO remote locations, and optional plugins. The reviewed org.kde.dolphin Flatpak bundles KDE release-service 26.08.3. Its /app/bin/dolphin command is a shell launcher that creates a first-run ksycoca service cache and execs /app/bin/dolphin-bin, the actual native image. The manifest grants the whole home directory, ~/.var/app, /media, /run/media, network, Wayland/X11, and UDisks2/Flatpak and KDE D-Bus access. KDE lists a Windows build; no macOS Dolphin package was verified. Do not conflate this file manager with Dolphin Emulator. [Official product](https://apps.kde.org/dolphin/) (First party); [exact Flathub listing](https://flathub.org/apps/org.kde.dolphin) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://apps.kde.org/dolphin/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.kde.dolphin) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.kde.dolphin/blob/master/org.kde.dolphin.json) declares `dolphin` as its launch command. The Linux process inventory includes `dolphin-bin`, with executable path `/app/bin/dolphin-bin`. The Flatpak per-app data and configuration root is `~/.var/app/org.kde.dolphin/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Local file operations need no network. Remote locations and KDE KIO plugins can access user-configured SMB, SFTP, WebDAV, cloud, and other endpoints, while network shares may be mounted through system facilities. The Flathub package grants --share=network; there is no stable vendor FQDN whose presence proves Dolphin. Investigate network events in the context of /app/bin/dolphin-bin, the org.kde.dolphin Flatpak identity, opened URL/protocol, KIO helper activity, and user action. Network contact to a generic KDE or file-server domain alone is weak installation evidence.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **KDE** [on the package listing](https://flathub.org/apps/org.kde.dolphin) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The KDE community develops Dolphin and many other open-source applications; KDE e.V. is the legal and financial nonprofit representative, registered under German law in 1997. KDE's official application page identifies Dolphin as a KDE file manager and displays its dolphin icon and screenshots. KDE is not a single commercial vendor, and a KDE logo or Flathub publisher display name is not a code-signing subject. The product appeared in public release announcements in 2006. [History source](https://ev.kde.org/whatiskdeev/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.kde.dolphin) (Third party).

## Analyst notes

Flathub installs run_dolphin.sh as /app/bin/dolphin after moving the native executable to /app/bin/dolphin-bin. The script executes kbuildsycoca6 on first launch, then execs dolphin-bin. The product CPE search for KDE Dolphin returned no exact NVD product CPE; Dolphin Emulator and generic KDE frameworks are different products. NVD keyword search found the October 2026 Dolphin CVE and an older April 2026 CVE outside the window. The 26.08.3 source version is newer than the October CNA affected range, but this does not establish the user's installed version. The 1997 founding year refers to KDE e.V., not Dolphin; the file manager was publicly released by 2006. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review full-home and removable-media access, destructive move/delete operations, remote share credentials and permissions, untrusted file previews/thumbnailers, optional plugins, custom service-menu commands, embedded terminal use, D-Bus interaction with host services, and the patch cadence of the bundled KDE release service. CVE-2026-110236 describes command execution through a crafted folder name in Dolphin 24.08.0–26.08.2; the reviewed Flatpak source pins 26.08.3, which is outside the CNA affected range, but confirm the deployed revision and relevant backports. An April 2026 sandbox-escape CVE predates this six-month window. A KDE e.V. legal identity does not establish a binary-signing certificate for this Flatpak.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T20:28:18Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-110236](https://nvd.nist.gov/vuln/detail/CVE-2026-110236) | 2026-10-13 | Crafted folder names containing shell metacharacters can escape quoting in Dolphin custom-command {path} substitution when a user double-clicks the view background. | 7.1 (v4.0, HIGH) |

## Threat intelligence and security research

- [KDE Dolphin 24.08.0 through 26.08.2 OS Command Injection via Crafted Folder Name](https://www.vulncheck.com/advisories/kde-dolphin-24.08.0-through-26.08.2-os-command-injection-via-crafted-folder-name) (2026-10-13 UTC): Third-party CNA advisory for CVE-2026-110236. User interaction with a crafted directory name can execute commands. Reviewed Flatpak source pins 26.08.3, newer than affected range; validate installed revision.

## Sources

- [Dolphin Flathub package and icon](https://flathub.org/apps/org.kde.dolphin) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.kde.dolphin/blob/master/org.kde.dolphin.json) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.kde.dolphin/blob/master/run_dolphin.sh) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://apps.kde.org/dolphin/) (First party)
- [Publisher or project history](https://ev.kde.org/whatiskdeev/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KDE+Dolphin) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
