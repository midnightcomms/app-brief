---
title: Kali Linux
slug: kali-linux
category: security
summary: Kali Linux distribution launcher for Windows Subsystem for Linux, providing a security testing environment inside Windows.
vendor: OffSec
website: https://www.kali.org/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:35:55Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store WSL distribution 9PKR34TNCV07; the Linux guest and its separately installed tools are not Windows executables.
  source: https://learn.microsoft.com/en-us/windows/wsl/install-manual
  source_party: third-party
indicators:
  binaries:
  - value: kali.exe
    role: Store WSL distribution launcher, observed in the exact KaliLinux.54290C8133FEE package family; require the guarded package path.
    source: https://github.com/microsoft/WSL/issues/5973
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\KaliLinux.54290C8133FEE_*__ey8k8hqnwqnmg\kali.exe
    role: Version-tolerant image selector for the observed Store package family; confirm the installed package full name on each host.
    source: https://github.com/microsoft/WSL/issues/5973
    source_party: third-party
  - value: C:\Program Files\WindowsApps\KaliLinux.54290C8133FEE_1.5.0.0_x64__ey8k8hqnwqnmg\kali.exe
    role: Historical full image from a user report; included as package-scope context only.
    source: https://github.com/microsoft/WSL/issues/5973
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Kali Linux

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kali+Linux). NVD's exact-name application CPE search returned no current Store WSL launcher identity; Kali operating-system or individual tool CPEs do not describe this Windows package.

## Application brief

[Kali Linux](https://www.kali.org/get-kali/) is a distribution assembled for penetration testing, security assessment, digital forensics, and training. This card concerns the **Windows Subsystem for Linux distribution launcher**, not every Kali image or any particular tool inside the guest. Microsoft links [Store item 9PKR34TNCV07](https://learn.microsoft.com/en-us/windows/wsl/install-manual) for Kali, and its [catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9PKR34TNCV07?market=US&languages=en-US) identifies package family `KaliLinux.54290C8133FEE_ey8k8hqnwqnmg` targeting Windows desktop. Launching the distribution can lead to many distinct Linux processes that are not described by this Windows image selector.

## Operating system support

This chart identity is a **Windows** Store package running a Kali Linux guest through WSL. [Kali's WSL guide](https://www.kali.org/docs/wsl/wsl-preparations/) covers Windows 10/11 installation requirements and notes that older WSL install methods may leave an outdated guest. Kali also distributes native Linux images, containers, and virtual machines, which are separate acquisition and telemetry scopes.

## Endpoint footprint

A [Microsoft WSL support issue](https://github.com/microsoft/WSL/issues/5973) records `kali.exe` under `C:\Program Files\WindowsApps\KaliLinux.54290C8133FEE_1.5.0.0_x64__ey8k8hqnwqnmg\`. That historical path and the current catalog package family support a version-tolerant WindowsApps selector for the launcher. A [third-party package inventory](https://exeatlas.com/es/descargar/kali-linux/) independently lists `kali.exe` for the same package name. Confirm the installed full package name, publisher identity, WSL distribution registration, and launcher path before assigning a hit. `wsl.exe` is shared by other distributions and is not a Kali indicator by itself.

## Network telemetry

The Store launcher has no verified application-exclusive destination. Guest package updates, security-tool downloads, VPNs, and assessment traffic depend on user choices and can be routed through WSL. Correlate network events with the registered distribution, guest process telemetry, user, target scope, and authorized engagement. A visit to `kali.org` alone does not establish installation or tool use.

## Signing certificates

The Microsoft catalog names **Kali Linux** as the Store publisher for this exact item. No installed launcher certificate subject, serial, or fingerprint was sampled. Store publisher metadata must not be treated as an observed Authenticode signer; collect the current package signature before adding a signer hunt.

## Company and iconography

[OffSec](https://www.offsec.com/blog/offsec-celebrates-20-years/) maintains Kali and its training ecosystem and traces its beginnings to **2006**. An [older OffSec account](https://www.offsec.com/blog/a-new-partnership/) calls **2007** its inception, so the precise corporate founding year is source-dependent. Kali's dragon mark appears on the [official download site](https://www.kali.org/get-kali/) and Store listing; the icon is an orientation cue, not a trustworthy endpoint identifier.

## Analyst notes

Presence is plausible on an approved red-team, forensic, developer, or training workstation. The launcher process does not reveal which guest tool ran or whether it had network or filesystem access. Check WSL configuration, mounted Windows paths, guest package list, process tree, target addresses, and approved assessment window before escalating.

## TPRM intake considerations

**Potential risk.** WSL gives the Linux guest access to Windows-mounted files and network services according to host configuration. Security testing packages can scan networks, capture or process credentials, and import potentially hostile samples. An out-of-date guest can also retain vulnerable tooling even when the Store launcher updates.

**Questions and evidence to request.** Identify the owner and approved use cases, permitted assessment targets, WSL version and isolation settings, update cadence for the guest and installed packages, access to corporate files and secrets, logging coverage inside WSL, data retention, incident handling, and removal process. Confirm whether Kali images or tools are pinned, mirrored, or obtained directly from public repositories.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:28:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware article was verified as assessing this exact Store launcher. Reports about individual Kali tools or adversaries using WSL are separate scopes.

## Sources

- [Microsoft WSL manual-install guide](https://learn.microsoft.com/en-us/windows/wsl/install-manual) (Third-party platform; exact Store ID; GET reviewed 2026-12-29 UTC)
- [Microsoft Store catalog for 9PKR34TNCV07](https://displaycatalog.mp.microsoft.com/v7.0/products/9PKR34TNCV07?market=US&languages=en-US) (Third-party platform; package family and Windows desktop target; GET reviewed 2026-12-29 UTC)
- [Kali WSL preparations](https://www.kali.org/docs/wsl/wsl-preparations/) (First party; WSL scope and installation; GET reviewed 2026-12-29 UTC)
- [Microsoft WSL issue with full Kali launcher path](https://github.com/microsoft/WSL/issues/5973) (Third-party user observation on Microsoft tracker; historical full image; GET reviewed 2026-12-29 UTC)
- [Kali package inventory](https://exeatlas.com/es/descargar/kali-linux/) (Third party; package name and executable; GET reviewed 2026-12-29 UTC)
- [OffSec 20-year history](https://www.offsec.com/blog/offsec-celebrates-20-years/) and [older inception account](https://www.offsec.com/blog/a-new-partnership/) (First party; differing 2006/2007 timelines and Kali relationship; GET reviewed 2026-12-29 UTC)
