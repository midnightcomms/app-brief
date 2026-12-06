---
title: LACT
slug: lact
category: utilities
summary: Linux GPU monitoring and tuning GUI backed by an optional privileged host daemon.
vendor: Ilya Zlobintsev and contributors
website: https://github.com/ilya-zlobintsev/LACT
updated: '2026-12-06'
updated_utc: '2026-12-06T20:12:59Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.github.ilya_zlobintsev.LACT
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: lact
      role: Reviewed Flathub launch process
      source: https://github.com/ilya-zlobintsev/LACT/blob/v0.10.1/Makefile
      source_party: first-party
    paths:
    - value: /app/bin/lact
      role: Reviewed Flathub launch executable image
      source: https://github.com/ilya-zlobintsev/LACT/blob/v0.10.1/Makefile
      source_party: first-party
    - value: ~/.var/app/io.github.ilya_zlobintsev.LACT/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'LACT: Polkit Authentication Bypass and Temporary File Handling Issues'
  url: https://security.opensuse.org/2026/08/31/lact-gpu-control.html
  published_utc: '2026-08-31'
  scope_note: SUSE first-party security research covers the root daemon and two CVEs in LACT v0.10.0.
    Upstream v0.10.1 includes fixes; the reviewed Flatpak pins v0.10.1, but installed revision
    and host daemon must be verified.
---

# LACT

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ilya-zlobintsev+LACT). No exact current NVD CPE was returned for the reviewed LACT product search; similar names and dependencies are excluded.

## Application brief

LACT monitors and configures AMD, Nvidia and Intel GPUs, including clocks, power limits, fan behavior and performance profiles where drivers support them. The reviewed io.github.ilya_zlobintsev.LACT Flatpak pins upstream v0.10.1. Its manifest runs /app/bin/startup.sh, which checks /run/lactd.sock, offers to install a host systemd unit through flatpak-spawn and pkexec or run0, then runs the native /app/bin/lact GUI. If enabled, /app/bin/daemon.sh starts flatbox and executes lact daemon against host GPU resources as a root-managed service. The GUI and daemon share the lact executable name but have different privilege and command-line contexts. [Official product](https://github.com/ilya-zlobintsev/LACT) (First party); [exact Flathub listing](https://flathub.org/apps/io.github.ilya_zlobintsev.LACT) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.github.ilya_zlobintsev.LACT) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/io.github.ilya_zlobintsev.LACT/blob/master/io.github.ilya_zlobintsev.LACT.yaml) declares `startup.sh` as its launch command. The Linux process inventory includes `lact`, with executable path `/app/bin/lact`. The Flatpak per-app data and configuration root is `~/.var/app/io.github.ilya_zlobintsev.LACT/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak has no direct --share=network grant. GUI-to-daemon communication uses the local UNIX socket /run/lactd.sock; it is not a remote service. LACT can export GPU metrics or use hooks under separate configuration, so any network telemetry must be tied to a configured exporter or user script rather than assumed from the app ID. Correlate /app/bin/lact, startup.sh and lact daemon command lines with /run/lactd.sock, lactd.service and GPU-control writes.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Ilya Zlobintsev** [on the package listing](https://flathub.org/apps/io.github.ilya_zlobintsev.LACT) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

LACT is a community open-source project led by Ilya Zlobintsev. A third-party repository index dates its creation to October 2020, and Flathub lists him as developer; no incorporated vendor entity or verified country of origin was found. The upstream repository supplies a GPU-control icon, but the icon and GitHub commit signatures do not establish the code signer of the installed Linux Flatpak. [History source](https://www.gstars.dev/repo/ilya-zlobintsev/LACT) (Third Party). [Flathub package and icon](https://flathub.org/apps/io.github.ilya_zlobintsev.LACT) (Third party).

## Analyst notes

The Flathub command is startup.sh, not the final native process. Its first-party wrapper invokes lact; Makefile installs target/release/lact to bindir, yielding /app/bin/lact. daemon.sh runs flatbox ... lact daemon using the same Flatpak identity and a host systemd unit. The reviewed manifest pins v0.10.1, whose first-party release notes include fixes for CVE-2026-75037 and CVE-2026-75038. NVD CPE keyword search returned no official exact LACT CPE, although both product-specific CVE records name LACT. No code-signing certificate subject or publisher country was established. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Treat the host daemon as privileged system software. Review who can reach /run/lactd.sock, Polkit policy, group membership, systemd service installation, host escapes through flatpak-spawn and flatbox, and whether profile hooks can run commands as root. Require patch level v0.10.1 or a vendor-equivalent backport because the two August 2026 CVEs affect versions through v0.10.0. Review overclocking and fan limits for hardware availability, change management, and logging. The Flatpak UI alone does not imply a running daemon; verify the host unit separately.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T20:12:59Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-75038](https://nvd.nist.gov/vuln/detail/CVE-2026-75038) | 2026-08-25 | LACT through v0.10.0 created predictable root-owned snapshot files without exclusive creation, allowing a local symlink or special-file attack that could cause denial of service under susceptible host settings. | 6.9 (v4.0, MEDIUM) |
| [CVE-2026-75037](https://nvd.nist.gov/vuln/detail/CVE-2026-75037) | 2026-08-25 | LACT through v0.10.0 used a peer PID for Polkit authorization, allowing a local socket-accessible user to race PID reuse and potentially execute profile hooks as root. | 7.3 (v4.0, HIGH) |

## Threat intelligence and security research

- [LACT: Polkit Authentication Bypass and Temporary File Handling Issues](https://security.opensuse.org/2026/08/31/lact-gpu-control.html) (2026-08-31 UTC): SUSE first-party security research covers the root daemon and two CVEs in LACT v0.10.0. Upstream v0.10.1 includes fixes; the reviewed Flatpak pins v0.10.1, but installed revision and host daemon must be verified.

## Sources

- [LACT Flathub package and icon](https://flathub.org/apps/io.github.ilya_zlobintsev.LACT) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.github.ilya_zlobintsev.LACT/blob/master/io.github.ilya_zlobintsev.LACT.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/ilya-zlobintsev/LACT/blob/v0.10.1/Makefile) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/io.github.ilya_zlobintsev.LACT) (Third party)
- [Publisher or project history](https://www.gstars.dev/repo/ilya-zlobintsev/LACT) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ilya-zlobintsev+LACT) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
