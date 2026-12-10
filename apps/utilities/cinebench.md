---
title: Cinebench
slug: cinebench
category: utilities
summary: Maxon CPU and GPU rendering benchmark built on the Cinema 4D and Redshift engine.
vendor: MAXON Computer GmbH
website: https://www.maxon.net/en/tech-info-cinebench
updated: '2026-12-10'
updated_utc: '2026-12-10T13:46:01Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store product 9PGZKJC81Q7J, plus Maxon website builds; endpoint package path is scoped to observed Store releases.
  source: https://www.microsoft.com/en-us/p/cinebench/9pgzkjc81q7j
  source_party: first-party
- name: macOS
  scope: Maxon 2026 macOS download and Homebrew cask; observed executable path is from an older release and must be checked on the installed build.
  source: https://www.maxon.net/en/downloads/cinebench-downloads
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Cinebench.exe
    role: Main Windows Store benchmark executable in exact Maxon package family
    source: https://processchecker.com/file/Cinebench.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\MAXONComputerGmbH.Cinebench_
    role: Versioned Maxon Microsoft Store package-root prefix; verify rsne5bsk8s7tj publisher suffix
    source: https://processchecker.com/file/Cinebench.exe.html
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Cinebench
      role: Observed macOS app executable name for historical R20/R23 bundles; verify current release before detection
      source: https://openbenchmarking.org/innhold/438be07c0beaf6503c036bf14302cff7fea6488a
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Cinebench.app/
      role: Current Homebrew 2026 app bundle target
      source: https://formulae.brew.sh/cask/cinebench
      source_party: third-party
recent_research: []
---

# Cinebench

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=cinebench). NVD exact Cinebench keyword search returned zero product CPEs on 2026-12-10; Cinema 4D, Redshift, and graphics drivers are distinct products.

## Application brief

Cinebench is Maxon's rendering benchmark for CPU and GPU performance. Its workload uses the Redshift renderer and a consistent scene, with multi-core, single-core, GPU, and newer simultaneous-multithreading tests. The exact [Microsoft Store product 9PGZKJC81Q7J](https://www.microsoft.com/en-us/p/cinebench/9pgzkjc81q7j) identifies MAXON Computer GmbH and advertises the Cinema 4D 2026 engine. Maxon's [2026 technical page](https://www.maxon.net/en/tech-info-cinebench) notes a new scoring scale; a Cinebench 2026 result should not be compared directly with Cinebench 2024 or R23.

## Operating system support

Maxon [publishes](https://www.maxon.net/en/downloads/cinebench-downloads) Cinebench 2026 for Windows x86-64, Windows ARM64, and macOS. The [hardware requirements](https://www.maxon.net/en/tech-info-cinebench) distinguish CPU, GPU, Apple Silicon, and Intel Mac support. No native Linux release of the reviewed 2026 application was established. The Microsoft Store, Maxon website zip, Homebrew macOS cask, and legacy R-series editions have separate package paths and can differ in version.

## Endpoint footprint

**Windows.** A [product-scoped file inventory](https://processchecker.com/file/Cinebench.exe.html) shows `Cinebench.exe` under the versioned `C:\Program Files\WindowsApps\MAXONComputerGmbH.Cinebench_*__rsne5bsk8s7tj\bin\` family. The family name agrees with the exact [Microsoft catalog identity](https://displaycatalog.mp.microsoft.com/v7.0/products/9PGZKJC81Q7J?market=US&languages=en-US). That observation is from an older Store release, so the generated path prefix is a package-family lead rather than proof that every current 2026 build has the same internal `bin` layout. Maxon's [technical instructions](https://www.maxon.net/en/tech-info-cinebench) also name `Cinebench.exe` for command-line benchmarking. Website zip extraction can put it outside WindowsApps and is not covered by the guarded Store query.

**macOS.** The [current Homebrew cask](https://formulae.brew.sh/cask/cinebench) targets `/Applications/Cinebench.app/` for the 2026 package. Older [R23 test tooling](https://openbenchmarking.org/innhold/438be07c0beaf6503c036bf14302cff7fea6488a) names the `Cinebench` executable inside the bundle, but it does not verify the 2026 executable name. The card therefore lists that name as context only while the product-specific bundle remains a reviewed path lead.

## Network telemetry

The renderer benchmark is a local CPU/GPU workload, and the reviewed Maxon [technical description](https://www.maxon.net/en/tech-info-cinebench) does not establish an exclusive runtime FQDN, IP, or port. Installation, updates, optional licensing, or support workflows may contact shared Maxon services, but those are not proven as Cinebench-only telemetry. A presence search should use the package-family path and `Cinebench.exe` plus version and signer; do not infer a Cinebench benchmark execution from generic Maxon or Redshift network traffic.

## Signing certificates

A third-party [Windows sample report](https://gridinsoft.com/online-virus-scanner/id/b64face29ff36f7ee88fc1283ea21b2ad98f9043c443a75e4ec9ef05ceae81de) observes signer **Maxon Computer GmbH** on a Cinebench executable, but it does not establish the current Store package's leaf fingerprint or the macOS 2026 signature. The Microsoft Store publisher and [Maxon license terms](https://www.maxon.net/en/legal/eula) identify the company separately from code signing. Check the installed file's signature and package family before a trust decision.

## Company and iconography

MAXON Computer GmbH is a German 3D software company founded in 1986, according to its parent group's [company profile](https://www.compliancecoc.nemetschek.com/en/brand/maxon) (third party). The current [Maxon legal notice](https://www.maxon.net/en/legal) places the company in Germany, and the [EULA](https://www.maxon.net/en/legal/eula) names it as Cinebench's licensor. This software firm is distinct from the Swiss motor manufacturer named maxon. Maxon's current Cinebench mark, renderer screenshots, and product branding appear on its [technical page](https://www.maxon.net/en/tech-info-cinebench) and Store listing.

## Analyst notes

Use exact Store product ID, package family, process path, and installed version together. A benchmark run can impose sustained CPU/GPU load that affects endpoint performance and thermal conditions. Different Cinebench major releases use different workloads and scoring ranges. The WindowsApps family observation is historical; do not assert a 2026 internal layout or certificate fingerprint without checking the installed build.

## TPRM intake considerations

**Potential risk.** Sustained CPU/GPU tests can disrupt shared workstations, laptops, virtual desktops, and production systems. The software includes licensed Maxon technology; commercial-use terms may vary by organization type and purpose. Distribution through a Store package or website archive has separate update and validation paths. Benchmark result disclosure may reveal hardware configuration even when the application does not transmit it itself.

**Questions and evidence to request.** Record the business owner, approved devices and test windows, CPU/GPU thermal limits, version and scoring baseline, package source and hash, signature verification, update cadence, commercial-use license position, result retention/sharing, and rollback or uninstall procedure. Confirm any observed network activity and macOS executable name on the deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:46:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security, malware, or threat research was verified as specifically assessing this Maxon Cinebench product. Reports about Cinema 4D, Redshift, GPU drivers, or a similarly named installer are not automatically Cinebench findings.

## Sources

- [Exact Microsoft Store product and package identity](https://displaycatalog.mp.microsoft.com/v7.0/products/9PGZKJC81Q7J?market=US&languages=en-US) (First party)
- [Maxon 2026 technical details and command-line name](https://www.maxon.net/en/tech-info-cinebench) (First party)
- [Maxon platform downloads](https://www.maxon.net/en/downloads/cinebench-downloads) (First party)
- [Maxon 2026 product announcement](https://www.maxon.net/en/article/maxon-introduces-cinebench-2026) (First party)
- [Windows Store package executable observation](https://processchecker.com/file/Cinebench.exe.html) (Third party)
- [macOS Homebrew 2026 bundle target](https://formulae.brew.sh/cask/cinebench) (Third party)
- [Historical Mac bundle executable observation](https://openbenchmarking.org/innhold/438be07c0beaf6503c036bf14302cff7fea6488a) (Third party)
- [Windows signer-name sample observation](https://gridinsoft.com/online-virus-scanner/id/b64face29ff36f7ee88fc1283ea21b2ad98f9043c443a75e4ec9ef05ceae81de) (Third party)
- [Maxon corporate founding and Germany](https://www.compliancecoc.nemetschek.com/en/brand/maxon) (Third party)
- [Maxon legal notice and Cinebench EULA](https://www.maxon.net/en/legal/eula) (First party)
- [NVD exact product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=cinebench) (Third party)
