---
title: Ubuntu on WSL
slug: ubuntu-wsl
category: developer-tools
summary: Canonical Ubuntu distribution package for Windows Subsystem for Linux.
vendor: Canonical
website: https://ubuntu.com/wsl
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: Windows
  scope: Microsoft Store product 9PDXGNCFSCZV; other distributions or client variants require separate
    evidence.
  source: https://www.microsoft.com/en-us/p/ubuntu/9pdxgncfsczv
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: ubuntu.exe
    role: Product-scoped Windows Store executable
    source: https://ubuntu.com/wsl/docs/latest/reference/distributions/
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\CanonicalGroupLimited.Ubuntu_
    role: Versioned Windows Store package root; verify family suffix
    source: https://blog.51cto.com/u_16099253/6924362
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9PDXGNCFSCZV
  name: Ubuntu
  identity_source: https://www.microsoft.com/en-us/p/ubuntu/9pdxgncfsczv
  corroboration_source: https://ubuntu.com/wsl
  scope_note: The chart listing uses Ubuntu; this brief uses Ubuntu on WSL for the same exact Store product
    ID. Endpoint indicators below are scoped to this package.
---

# Ubuntu on WSL

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ubuntu+on+WSL). No CPE was verified for this exact Windows Store package; broader vendor or product records require affected-build matching.

## Application brief

The Store Ubuntu package registers the unversioned Ubuntu distro for WSL. Canonical maps AppxPackage CanonicalGroupLimited.Ubuntu, distro name Ubuntu, and launcher ubuntu.exe. Store ID 9PDXGNCFSCZV maps to CanonicalGroupLimited.Ubuntu_79rhkp1fndgsc. Versioned LTS packages and imported WSL images are different identities. [Store identity](https://www.microsoft.com/en-us/p/ubuntu/9pdxgncfsczv) (third-party distributor metadata).

## Endpoint footprint

Canonical names ubuntu.exe as the launcher for this exact Appx package. A separate package-path observation places CanonicalGroupLimited.Ubuntu_ under C:\Program Files\WindowsApps. Per-user execution aliases can point to stubs, so prefer package registration plus exact family and guarded launcher path. Linux processes inside WSL alone do not identify this Store package. [Endpoint source](https://ubuntu.com/wsl/docs/latest/reference/distributions/). Hunt for the exact executable only with path prefix C:\Program Files\WindowsApps\CanonicalGroupLimited.Ubuntu_; validate full package family, signer, and installed version before attributing an event.

## Operating system support

The reviewed identity is the Windows Store product [9PDXGNCFSCZV](https://www.microsoft.com/en-us/p/ubuntu/9pdxgncfsczv). This card does not infer a macOS or Linux native client from the same service or brand. Ubuntu's Linux userland runs inside WSL and is not a separate Linux desktop application on this Windows chart.

## Network telemetry

Ubuntu updates, apt repositories, developer tools, and user code can generate traffic within WSL. No Ubuntu-only destination identifies the Store installation. Correlate distro registration, package identity, WSL command line, and host network telemetry.

## Signing certificates

The Store publisher and package identity are known, but no current executable leaf certificate fingerprint or independently verified signer subject was established. Verify the installed AppX and PE signature before a signer policy.

## Company and iconography

Canonical says it was founded in 2004; Canonical Group Limited is registered in the United Kingdom. The Ubuntu circle-of-friends icon identifies the Store distribution, while the WSL runtime is maintained by Microsoft. [Product or company source](https://ubuntu.com/wsl/docs/latest/reference/distributions/) (first party).

## Analyst notes

Installation, launch, account sign-in, and content use are separate observations. The guarded package executable supports the narrower endpoint-presence claim. Confirm registration, version, file signature, user context, and service logs before drawing behavioral conclusions.

## TPRM intake considerations

**Potential risk.** WSL gives users a Linux userland and package manager on Windows. Toolchains, Windows drive mounts, container workflows, and network paths extend the execution surface.

**Questions and evidence to request.** Confirm approved developer use, distro version, repositories, root access, mounted drives, WSL network logging, patch cadence, and inventory of distro variants.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:45:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as specifically assessing this exact Windows Store package. Broader vendor, platform, and similarly named product stories need component and version matching before inclusion.

## Sources

- [Store listing](https://www.microsoft.com/en-us/p/ubuntu/9pdxgncfsczv) (Third party)
- [Microsoft package metadata](https://displaycatalog.mp.microsoft.com/v7.0/products/9PDXGNCFSCZV?market=US&languages=en-US) (Third party)
- [Executable evidence](https://ubuntu.com/wsl/docs/latest/reference/distributions/) (First party)
- [Product or company source](https://ubuntu.com/wsl/docs/latest/reference/distributions/) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ubuntu+on+WSL) (Third party)
