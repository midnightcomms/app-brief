---
title: Deskflow
slug: deskflow
category: remote-access
summary: Cross-platform keyboard, mouse, and clipboard sharing across computers.
vendor: Deskflow Developers
website: https://deskflow.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:09Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://github.com/deskflow/deskflow
  source_party: first-party
- name: macOS
  scope: Official Mac desktop app; GUI and client/server core image evidence is listed below.
  source: https://github.com/deskflow/deskflow
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.deskflow.deskflow
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: deskflow
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.deskflow.deskflow/blob/master/org.deskflow.deskflow.yml
      source_party: third-party
    - source_party: third-party
      value: deskflow-core
      role: Tagged upstream client/server core target installed by the reviewed Flatpak
      source: https://github.com/deskflow/deskflow/blob/v1.27.0/src/apps/deskflow-core/CMakeLists.txt
      detect: true
    paths:
    - value: /app/bin/deskflow
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.deskflow.deskflow/blob/master/org.deskflow.deskflow.yml
      source_party: third-party
      detect: true
    - source_party: third-party
      value: /app/bin/deskflow-core
      role: Tagged upstream core executable in the Flatpak /app prefix
      source: https://github.com/deskflow/deskflow/blob/v1.27.0/src/apps/deskflow-core/CMakeLists.txt
      detect: true
    - value: ~/.var/app/org.deskflow.deskflow/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: deskflow
      role: Mac Deskflow graphical application image observed in project issue
      source: https://github.com/deskflow/deskflow/issues/9271
      source_party: third-party
    - value: deskflow-core
      role: Deskflow client/server core invoked from the Mac app bundle in project CLI guide
      source: https://github.com/deskflow/deskflow/wiki/Command-Line/1dd9cf1b85b3ce9539f4d16c83189dbc8b0b3266
      source_party: first-party
    paths:
    - value: /Applications/Deskflow.app/Contents/MacOS/deskflow
      role: Mac graphical application executable observed in a Deskflow 1.25.0 issue
      source: https://github.com/deskflow/deskflow/issues/9271
      source_party: third-party
    - value: /Applications/Deskflow.app/Contents/MacOS/deskflow-core
      role: Mac core executable in project command-line guide
      source: https://github.com/deskflow/deskflow/wiki/Command-Line/1dd9cf1b85b3ce9539f4d16c83189dbc8b0b3266
      source_party: first-party
recent_research:
- title: Odd-length DSOP options vector causes out-of-bounds read in Deskflow client
  url: https://github.com/deskflow/deskflow/security/advisories/GHSA-gmvh-3c73-m5gg
  published_utc: '2026-06-30'
  scope_note: First-party GHSA and CVE-2026-63409; affected 1.17.0 through older 1.26.0 builds,
    patched in 1.26.0.296. Client connects to an attacker-controlled server. Reviewed Flatpak
    pins 1.27.0.
- title: Clipboard receiver can accumulate data beyond Deskflow's configured clipboard size limit
  url: https://github.com/deskflow/deskflow/security/advisories/GHSA-jf7g-qghg-p54x
  published_utc: '2026-07-03'
  scope_note: First-party GHSA and CVE-2026-65976; malicious connected peer can exhaust memory
    on client or server; patched in 1.26.0.300. Reviewed Flatpak pins 1.27.0.
- title: Deskflow <= 1.26.0 - Unauthenticated server-controlled out-of-bounds read in ServerProxy::setOptions
    / translateKey modifier-table indexing
  url: https://github.com/deskflow/deskflow/security/advisories/GHSA-8rcq-7w87-h64j
  published_utc: '2026-07-03'
  scope_note: First-party GHSA and CVE-2026-65832; crafted DSOP modifier value can leak process
    memory or crash a connected client; patched in 1.26.0.299. Reviewed Flatpak pins 1.27.0.
- title: Single-byte LSYN language payload causes uncaught exception in client
  url: https://github.com/deskflow/deskflow/security/advisories/GHSA-8hqj-422h-c6jx
  published_utc: '2026-09-10'
  scope_note: First-party GHSA; client denial of service from malicious server, patched in 1.26.0.434.
    No known CVE ID; do not count it in CVE total. Reviewed Flatpak pins 1.27.0.
---

# Deskflow

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:deskflow:deskflow:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Deskflow). NVD has the product family a:deskflow:deskflow; match affected versions to the installed Flathub build. NVD returns versioned a:deskflow:deskflow entries through older builds; family membership is not evidence that the reviewed v1.27.0 is affected by each historical CVE.

## Application brief

Deskflow is a software KVM for sharing one computer's keyboard and mouse with other computers while each machine retains its own display and applications. A server accepts peers and sends input events; connected clients can also exchange clipboard content. The reviewed org.deskflow.deskflow Flatpak builds upstream v1.27.0 from source. Its command and Linux GUI executable are /app/bin/deskflow, and the same tagged CMake source installs /app/bin/deskflow-core for client/server sessions. The Flatpak grants network, Wayland and fallback X11, IPC, and GPU access. Upstream also ships Windows and macOS builds, but these /app paths are Linux Flatpak-specific. [Official product](https://deskflow.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.deskflow.deskflow) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://github.com/deskflow/deskflow) (first-party).
- **macOS:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://github.com/deskflow/deskflow) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.deskflow.deskflow) (third-party).

## Endpoint footprint

Deskflow's [Mac command-line guide](https://github.com/deskflow/deskflow/wiki/Command-Line/1dd9cf1b85b3ce9539f4d16c83189dbc8b0b3266) places `deskflow-core` under `/Applications/Deskflow.app/Contents/MacOS/` for client or server sessions (first-party). A [version 1.25.0 Mac issue](https://github.com/deskflow/deskflow/issues/9271) shows the GUI executable `deskflow` in the same bundle (third-party product report; reviewed 2026-12-06T21:22:09Z). The project also describes separate client/server binaries; the GUI and core images above are presence leads, while exact active component and listening role should be checked in the local process tree. The project [documents Mac bundle accessibility and firewall setup](https://github.com/deskflow/deskflow/wiki/Running-on-macOS).

The reviewed [Flatpak manifest](https://github.com/flathub/org.deskflow.deskflow/blob/master/org.deskflow.deskflow.yml) declares `deskflow` as its launch command. The Linux process inventory includes `deskflow`, with executable path `/app/bin/deskflow`. The Flatpak per-app data and configuration root is `~/.var/app/org.deskflow.deskflow/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Linux context path:** `~/.config/Deskflow/Deskflow.conf` — Upstream Linux GUI configuration location; Flatpak XDG redirection may vary [Source](https://github.com/deskflow/deskflow/wiki/GUI-Settings) (First party).

## Network telemetry

Deskflow uses a configurable TCP server port; upstream protocol code and settings document 24800 as the default. Expect direct peer-to-peer connections between the server and client computers, often on a LAN; the server can bind broadly unless its interface is constrained. TLS is enabled by default according to upstream documentation, though administrators can disable it, so verify negotiated TLS and peer trust on endpoints. Correlate a listening or outgoing TCP 24800 flow with /app/bin/deskflow-core, the org.deskflow.deskflow Flatpak ID, config, and host role. A port-24800 event alone also fits Synergy, Barrier, Input Leap, and unrelated services and is not product proof.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Deskflow Developers** [on the package listing](https://flathub.org/apps/org.deskflow.deskflow) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Deskflow is maintained by a distributed open-source developer community and was created in 2024 as the community-driven upstream of Synergy, Input Leap, and Barrier. Synergy App Ltd contributes, but is not identified here as the legal publisher of the Deskflow Flatpak. A project country of origin was not established. The upstream and Flathub Deskflow icons identify branding only; neither proves the executable signer. [History source](https://github.com/deskflow/deskflow/wiki/History) (First Party). [Flathub package and icon](https://flathub.org/apps/org.deskflow.deskflow) (Third party).

## Analyst notes

The exact Flathub manifest pins Deskflow v1.27.0 and command deskflow. Tagged CMake installs the GUI target deskflow and core target deskflow-core to CMAKE_INSTALL_BINDIR, which is /app/bin for this Flatpak build. GUI settings are stored in an XDG-config Deskflow/Deskflow.conf location and the Flatpak per-app root is ~/.var/app/org.deskflow.deskflow/. The first-party history says Deskflow became the community upstream of Synergy in 2024; older Synergy history must not be presented as the Deskflow founding year. NVD returned the a:deskflow:deskflow family, but current v1.27.0 is newer than enumerated CPE version records and each advisory must be compared to installed build. The TLS peer certificate is separate from an application code-signing certificate; no Linux Flatpak binary signer subject was verified. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review cross-device trust, LAN segmentation, server exposure, clipboard data sensitivity, TLS enablement and certificate/fingerprint verification, peer allowlisting, input-control authorization, Wayland portal grants, and revocation when a device leaves the fleet. A compromised server or connected peer can influence keyboard input and clipboard content; three product CVEs published in August 2026 affect older clients/receivers, and a September GHSA without a CVE describes a client crash. The reviewed v1.27.0 source tag is later than their stated 1.26.0 continuous-build fixes, but verify the installed Flatpak revision. Upstream says its macOS direct builds are not Apple-notarized; that does not establish any signer for this Linux Flatpak.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 3.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T20:28:18Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-65976](https://nvd.nist.gov/vuln/detail/CVE-2026-65976) | 2026-08-17 | A connected Deskflow peer can stream clipboard chunks beyond the configured limit and exhaust receiver memory on client or server. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-65832](https://nvd.nist.gov/vuln/detail/CVE-2026-65832) | 2026-08-17 | An attacker-controlled Deskflow server can send a crafted DSOP modifier value that causes an out-of-bounds client read, exposing four bytes of memory or crashing the client. | 8.2 (v3.1, HIGH) |
| [CVE-2026-63409](https://nvd.nist.gov/vuln/detail/CVE-2026-63409) | 2026-08-17 | A malicious Deskflow server can send an odd-length DSOP options vector that causes the connected client to read beyond the vector and crash. | 8.2 (v3.1, HIGH) |

## Threat intelligence and security research

- [Odd-length DSOP options vector causes out-of-bounds read in Deskflow client](https://github.com/deskflow/deskflow/security/advisories/GHSA-gmvh-3c73-m5gg) (2026-06-30 UTC): First-party GHSA and CVE-2026-63409; affected 1.17.0 through older 1.26.0 builds, patched in 1.26.0.296. Client connects to an attacker-controlled server. Reviewed Flatpak pins 1.27.0.
- [Clipboard receiver can accumulate data beyond Deskflow's configured clipboard size limit](https://github.com/deskflow/deskflow/security/advisories/GHSA-jf7g-qghg-p54x) (2026-07-03 UTC): First-party GHSA and CVE-2026-65976; malicious connected peer can exhaust memory on client or server; patched in 1.26.0.300. Reviewed Flatpak pins 1.27.0.
- [Deskflow <= 1.26.0 - Unauthenticated server-controlled out-of-bounds read in ServerProxy::setOptions / translateKey modifier-table indexing](https://github.com/deskflow/deskflow/security/advisories/GHSA-8rcq-7w87-h64j) (2026-07-03 UTC): First-party GHSA and CVE-2026-65832; crafted DSOP modifier value can leak process memory or crash a connected client; patched in 1.26.0.299. Reviewed Flatpak pins 1.27.0.
- [Single-byte LSYN language payload causes uncaught exception in client](https://github.com/deskflow/deskflow/security/advisories/GHSA-8hqj-422h-c6jx) (2026-09-10 UTC): First-party GHSA; client denial of service from malicious server, patched in 1.26.0.434. No known CVE ID; do not count it in CVE total. Reviewed Flatpak pins 1.27.0.

## Sources

- [Deskflow Flathub package and icon](https://flathub.org/apps/org.deskflow.deskflow) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.deskflow.deskflow/blob/master/org.deskflow.deskflow.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.deskflow.deskflow/blob/master/org.deskflow.deskflow.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/deskflow/deskflow) (First party)
- [Publisher or project history](https://github.com/deskflow/deskflow/wiki/History) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Deskflow) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
