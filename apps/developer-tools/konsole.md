---
title: Konsole
slug: konsole
category: developer-tools
summary: KDE terminal emulator with tabs, profiles, command shells, and saved output.
vendor: KDE Community / KDE e.V.
website: https://apps.kde.org/konsole/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:29:48Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.kde.konsole
  source_party: third-party
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://apps.kde.org/konsole/
  source_party: first-party
- name: macOS
  scope: KDE lists macOS nightly builds; upstream source defines the native executable, with no universal Mac install path.
  source: https://apps.kde.org/konsole/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "konsole"
      role: "KDE lists macOS nightly builds; upstream source defines the native executable, with no universal Mac install path."
      source: "https://github.com/KDE/konsole/blob/master/src/CMakeLists.txt"
      source_party: "first-party"
      detect: true
    paths:
    - value: "/Applications/KF6/konsole.app/Contents/MacOS/konsole"
      role: "Observed KDE KF6/Craft installation in a 2024 bug report; historical and distribution-specific context only"
      source: "https://mail.kde.org/pipermail/kde-mac/2024-May/009846.html"
      source_party: "third-party"
      detect: false
  Linux:
    processes:
    - value: konsole
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.kde.konsole/blob/master/org.kde.konsole.json
      source_party: third-party
    paths:
    - value: /app/bin/konsole
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.kde.konsole/blob/master/org.kde.konsole.json
      source_party: third-party
      detect: true
    - value: ~/.var/app/org.kde.konsole/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'USN-8752-1: Konsole vulnerability'
  url: https://ubuntu.com/security/notices/USN-8752-1
  published_utc: '2026-09-14'
  scope_note: Canonical backport for older Ubuntu Konsole packages fixes crafted-URL code execution,
    CVE-2025-49091. The CVE was published in 2025 and upstream fixed in 25.04.2; the reviewed
    26.08.3 Flatpak is a separate newer channel.
- title: 'KDE Konsole Memory Exhaustion: 8 MB of Output, 4.9 GB of RAM'
  url: https://www.eresussec.com/en/blog/kde-konsole-kitty-graphics-memory-exhaustion
  published_utc: '2026-12-04'
  scope_note: Third-party lab report reproduces kitty-graphics image-cache growth on 26.08.2/26.08.3.
    The author says no CVE will be assigned and no public fixed-release mapping was verified.
---

# Konsole

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Konsole). No exact current NVD CPE was returned for the reviewed Konsole product search; similar names and dependencies are excluded. No exact KDE Konsole CPE was returned by NVD keyword search. Exclude ClusterLabs Hawk HA Web Konsole, generic consoles, and the Flatpak runtime; CVE-2025-49091 is a real Konsole CVE but was published before the six-month window.

## Application brief

Konsole is KDE’s Qt terminal emulator. It renders shell output, provides tabs and configurable profiles, lets users run local commands and SSH clients, and supports bookmarks, text search, activity alerts, and output capture. The exact org.kde.konsole Flatpak builds KDE Konsole 26.08.3 from a pinned source archive and launches the native /app/bin/konsole image. The Flatpak explicitly disables libssh during compilation. KDE’s product page lists Linux, Windows, and macOS, but the Windows and macOS links shown there are nightly, unstable builds; the Linux process and path evidence remains scoped to the Flatpak, while the Mac inventory below is scoped to upstream builds and an older KF6 installation. [Official product](https://apps.kde.org/konsole/) (First party); [exact Flathub listing](https://flathub.org/apps/org.kde.konsole) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.kde.konsole) (third-party).
- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://apps.kde.org/konsole/) (first-party).
- **macOS:** KDE lists macOS nightly builds; upstream source defines the native executable, with no universal Mac install path. [Source](https://apps.kde.org/konsole/) (first-party).

## Endpoint footprint

**macOS inventory.** The KDE [source build](https://github.com/KDE/konsole/blob/master/src/CMakeLists.txt) defines `konsole` as the executable and sets a macOS bundle name. A [2024 KDE bug report](https://mail.kde.org/pipermail/kde-mac/2024-May/009846.html) records `/Applications/KF6/konsole.app/Contents/MacOS/konsole`; this older KF6/Craft layout is context only, not the universal location of current nightly builds.

The reviewed [Flatpak manifest](https://github.com/flathub/org.kde.konsole/blob/master/org.kde.konsole.json) declares `konsole` as its launch command. The Linux process inventory includes `konsole`, with executable path `/app/bin/konsole`. The Flatpak per-app data and configuration root is `~/.var/app/org.kde.konsole/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Linux context path:** `~/.var/app/org.kde.konsole/data/konsole/` — Per-user Flatpak XDG data for custom profiles and schemes; derived from KDE XDG_DATA_HOME documentation. [Source](https://docs.kde.org/stable_kf6/en/konsole/konsole/profiles.html) (First party).

## Network telemetry

Konsole is a terminal interface, so network activity usually belongs to user-selected child commands such as ssh, curl, package managers, or development tools rather than an inherent Konsole service. The Flatpak grants network for downloadable color schemes and allows org.freedesktop.Flatpak D-Bus access to run host commands. Correlate /app/bin/konsole, its Flatpak identity, child process tree, command arguments, and user/session context before attributing any connection to a Konsole workflow. The disabled libssh build option does not prevent a user from launching an independent ssh client.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **KDE** [on the package listing](https://flathub.org/apps/org.kde.konsole) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Konsole is maintained by the international KDE community, with KDE e.V. as its German nonprofit legal and financial steward. KDE e.V. formed in 1997, while the wider KDE desktop project began in 1996. KDE’s app listing shows the Konsole terminal icon and credits KDE; the Flathub manifest renames the icon from utilities-terminal. Neither the icon nor a store publisher label proves a signing certificate. [History source](https://timeline.kde.org/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.kde.konsole) (Third party).

## Analyst notes

The KDE project was announced in 1996, and KDE e.V. was founded in Tübingen, Germany in 1997; the top-level year/country describe the legal supporting organization, not a verified Konsole first-release date. The exact Flatpak source is Konsole 26.08.3, newer than the upstream 25.04.2 fix for CVE-2025-49091. Ubuntu USN-8752-1 published in September 2026 addresses older Ubuntu packages and references a CVE first published in June 2025, outside this six-month CVE table. The December kitty-graphics finding is third-party research with a disputed/unpublished fixed-release status, so do not assert that this build is remediated. NVD keyword search returned no exact Konsole CPE; unrelated HA Web Konsole and Flatpak platform CVEs are excluded. No Linux Flatpak code-signing subject was verified. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Treat terminal access as a general code-execution capability: define who may open shells, which host commands and remote destinations are allowed, how shell history and saved output are protected, and whether profiles auto-run commands. Review the Flatpak host-command D-Bus permission and any enterprise overrides; sandboxing alone does not confine commands intentionally launched on the host. The 2026-09 Ubuntu notice backports a fix for a 2025 crafted-URL Konsole CVE into old distro packages; it does not establish exposure in the reviewed 26.08.3 Flatpak. A December 2026 researcher reported kitty-graphics memory exhaustion in 26.08.3, but no public fixed package or CVE was verified; assess terminal output from untrusted sources and resource limits.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:28:18Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [USN-8752-1: Konsole vulnerability](https://ubuntu.com/security/notices/USN-8752-1) (2026-09-14 UTC): Canonical backport for older Ubuntu Konsole packages fixes crafted-URL code execution, CVE-2025-49091. The CVE was published in 2025 and upstream fixed in 25.04.2; the reviewed 26.08.3 Flatpak is a separate newer channel.
- [KDE Konsole Memory Exhaustion: 8 MB of Output, 4.9 GB of RAM](https://www.eresussec.com/en/blog/kde-konsole-kitty-graphics-memory-exhaustion) (2026-12-04 UTC): Third-party lab report reproduces kitty-graphics image-cache growth on 26.08.2/26.08.3. The author says no CVE will be assigned and no public fixed-release mapping was verified.

## Sources

- [Upstream Mac executable and bundle metadata](https://github.com/KDE/konsole/blob/master/src/CMakeLists.txt) (First party)
- [Observed historical KF6 Mac install path](https://mail.kde.org/pipermail/kde-mac/2024-May/009846.html) (Third party)
- [Konsole Flathub package and icon](https://flathub.org/apps/org.kde.konsole) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.kde.konsole/blob/master/org.kde.konsole.json) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.kde.konsole/blob/master/org.kde.konsole.json) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://apps.kde.org/konsole/) (First party)
- [Publisher or project history](https://timeline.kde.org/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Konsole) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
