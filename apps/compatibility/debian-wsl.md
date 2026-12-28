---
title: Debian for WSL
slug: debian-wsl
category: compatibility
summary: Debian GNU/Linux distribution launcher and root filesystem for Windows Subsystem for Linux.
vendor: The Debian Project
website: https://wiki.debian.org/InstallingDebianOn/Microsoft/Windows/SubsystemForLinux
chart_aliases:
- source_type: windows
  source_id: 9MSVKQC78PK6
  name: Debian
  identity_source: https://www.microsoft.com/en-us/p/debian/9msvkqc78pk6
  corroboration_source: https://wiki.debian.org/InstallingDebianOn/Microsoft/Windows/SubsystemForLinux
  scope_note: Exact legacy Microsoft Store Debian GNU/Linux WSL desktop package, family TheDebianProject.DebianGNULinux_76v4gfsz19hv4;
    newer tar-based wsl --install distributions and native Debian machines have different footprints.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Windows host with WSL 1 or WSL 2 and exact Microsoft Store Debian distribution package; Debian Linux
    runs as a guest environment.
  source: https://wiki.debian.org/InstallingDebianOn/Microsoft/Windows/SubsystemForLinux
  source_party: first-party
indicators:
  binaries:
  - value: debian.exe
    role: Legacy Store distribution launcher image observed under exact Debian package family; short-lived
      and absent from newer tar-based WSL installs
    source: https://phaidra.ustp.at/api/object/o:5177/get
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\TheDebianProject.DebianGNULinux_*__76v4gfsz19hv4\debian.exe
    role: Version- and architecture-tolerant image pattern from Debian WSL forensic observation and current
      exact Store family
    source: https://phaidra.ustp.at/api/object/o:5177/get
    source_party: third-party
  - value: C:\Users\<user>\AppData\Local\Packages\TheDebianProject.DebianGNULinux_76v4gfsz19hv4\LocalState\ext4.vhdx
    role: Possible WSL 2 Debian guest filesystem disk; context only because WSL version and storage location
      vary
    source: https://phaidra.ustp.at/api/object/o:5177/get
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Debian for WSL

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Debian+WSL). NVD search did not establish an exact CPE for the reviewed Debian for WSL product. Similar names and other editions are excluded.

## Application brief

The [Debian WSL guide](https://wiki.debian.org/InstallingDebianOn/Microsoft/Windows/SubsystemForLinux) describes a Debian command-line environment running through Windows Subsystem for Linux, with WSL 1 or WSL 2 depending on the Windows configuration. The Store package installs a distribution launcher and Debian root filesystem; users can install additional Linux packages, run tools, or open Linux graphical programs with WSL integration. It is a development and compatibility environment, not one continuously running Debian Windows process. A native Debian system and newer WSL tar-based distribution format are separate identities.

## Operating system support

The **host application** reviewed here is for Windows desktop with WSL. The guest workload is Debian GNU/Linux. This Store chart does not establish a native Linux desktop installation or macOS support. WSL may be installed independently of this Debian package.

## Endpoint footprint

The [exact Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9MSVKQC78PK6?market=US&languages=en-US) reports package family `TheDebianProject.DebianGNULinux_76v4gfsz19hv4`, desktop target, and application ID `debian`. A [product-specific WSL forensic study](https://phaidra.ustp.at/api/object/o:5177/get) observed the legacy `debian.exe` launcher under `C:\Program Files\WindowsApps\TheDebianProject.DebianGNULinux_(...)_x64__76v4gfsz19hv4\debian.exe`; it also discusses the distribution’s per-user data. The detector requires `debian.exe` and the exact Store family, while allowing package version and architecture to vary. Microsoft documents `WindowsApps` as the [default MSIX package volume](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes); moved volumes need separate checks. A launcher run may be brief; later Linux processes appear through WSL infrastructure, so check package inventory and distro registration too. `wsl.exe` alone is not Debian-specific.

## Network telemetry

Guest Debian packages may contact configured APT repositories, user services, SSH endpoints, or other application destinations. These reflect guest workloads, not a fixed Store package beacon. A connection to a Debian mirror does not prove this Windows Store launcher is installed. Correlate WSL distribution identity, guest process, Windows host user, package version, and network destination.

## Signing certificates

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9MSVKQC78PK6?market=US&languages=en-US) lists publisher display name The Debian Project and opaque package publisher certificate name `CN=51C4C664-ED6E-40E8-A008-10EFD2F72288`. This is package identity metadata, not a verified leaf signature of each guest executable. No leaf issuer, serial, expiry, or fingerprint was established for `debian.exe` in this review.

## Company and iconography

[Debian’s project history](https://www.debian.org/doc/manuals/project-history/intro) dates the project’s founding to **16 August 1993** by Ian Murdock. Its [detailed history](https://www.debian.org/doc/manuals/project-history/detailed.en.html) places the origin at Purdue University in the United States. Debian is a volunteer software project rather than an incorporated vendor; those dates are project history, not a company registration. The [Store listing](https://www.microsoft.com/en-us/p/debian/9msvkqc78pk6) uses Debian’s spiral mark as a recognition cue, not endpoint evidence.

## Analyst notes

The exact Store family is necessary to separate this launcher from other WSL distributions and arbitrary `debian.exe` files. A modern `wsl --install Debian` deployment may use a tar-based format without this launcher, so a negative launcher search does not rule out a Debian WSL guest. Check WSL distribution registration, virtual disk storage, package inventory, user activity, and data transfers before conclusions.

## TPRM intake considerations

**Potential risk.** WSL provides a broad Linux package ecosystem and can access mounted Windows files and network services. Guest processes may be less visible to Windows-only controls, and root filesystems or virtual disks can contain source code, credentials, and sensitive data. Guest updates and host WSL updates follow different channels.

**Questions and evidence to request.** Which WSL version, Debian distribution format, package sources, and update owners are approved? Who can install guest packages or run services? How are guest processes, network activity, mounts, secrets, and filesystem images inventoried and logged? Request backup and deletion policy for the distro, vulnerability handling for individual guest packages, provenance of the Store launcher, and offboarding controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:21:24Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month story was promoted as a vulnerability or compromise of this exact Store launcher. The [WSL forensic study](https://phaidra.ustp.at/api/object/o:5177/get) is useful historical detection research but predates this six-month window. Treat a generic report about WSL abuse as context until it names the Debian package or observed guest behavior.

## Sources

- [Exact Microsoft Store listing](https://www.microsoft.com/en-us/p/debian/9msvkqc78pk6) (Store platform; ranked identity and spiral icon; reviewed 2026-12-28T16:18:55Z)
- [Exact Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9MSVKQC78PK6?market=US&languages=en-US) (Store platform; package family, application ID and publisher subject; reviewed 2026-12-28T16:18:55Z)
- [Debian WSL guide](https://wiki.debian.org/InstallingDebianOn/Microsoft/Windows/SubsystemForLinux) (First-party project wiki; product purpose, WSL variants and guest behavior; reviewed 2026-12-28T16:18:55Z)
- [Debian project introduction](https://www.debian.org/doc/manuals/project-history/intro) (First party; 1993 project founding and non-commercial nature; reviewed 2026-12-28T16:18:55Z)
- [Detailed Debian history](https://www.debian.org/doc/manuals/project-history/detailed.en.html) (First party; Purdue origin in United States; reviewed 2026-12-28T16:18:55Z)
- [WSL2 Forensics: Detection, Analysis & Revirtualization](https://phaidra.ustp.at/api/object/o:5177/get) (Third-party academic study; observed Debian launcher image and guest filesystem artifacts; reviewed 2026-12-28T16:18:55Z)
- [Microsoft MSIX installation rules](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) (First-party platform documentation; default image volume and caveats; reviewed 2026-12-28T16:18:55Z)
