---
title: Prism Launcher
slug: prism-launcher
category: gaming
summary: Minecraft instance, runtime, and modpack manager for desktop systems.
vendor: Prism Launcher Contributors
website: https://prismlauncher.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:29:48Z'
supported_os:
- name: Windows
  scope: Official desktop release; no Windows executable is asserted here.
  source: https://prismlauncher.org/download/
  source_party: first-party
- name: macOS
  scope: Official macOS build; upstream CMake specifies native executable and a current upstream issue records the installed app path.
  source: https://prismlauncher.org/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub package and executable.
  source: https://flathub.org/apps/org.prismlauncher.PrismLauncher
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "prismlauncher"
      role: "Official macOS build; upstream CMake specifies native executable and a current upstream issue records the installed app path."
      source: "https://github.com/PrismLauncher/PrismLauncher/blob/develop/CMakeLists.txt"
      source_party: "first-party"
      detect: true
    paths:
    - value: "/Applications/Prism Launcher.app/Contents/MacOS/prismlauncher"
      role: "Current issue crash report path for a macOS installation; bundle display name and location can vary by release or packaging"
      source: "https://github.com/PrismLauncher/PrismLauncher/issues/5757"
      source_party: "third-party"
      detect: false
  Linux:
    processes:
    - value: prismrun
      role: Main Linux Flatpak process
      source: https://github.com/PrismLauncher/flatpak/blob/main/org.prismlauncher.PrismLauncher.yml
      source_party: first-party
    paths:
    - value: /app/bin/prismrun
      role: Main Linux Flatpak executable image
      source: https://github.com/PrismLauncher/flatpak/blob/main/org.prismlauncher.PrismLauncher.yml
      source_party: first-party
recent_research: []
---

# Prism Launcher

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=prism+launcher). An exact current NVD CPE for the Prism Launcher Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

Prism Launcher manages separate Minecraft instances, Java runtimes, accounts, and mod loaders. It can import modpacks and download community packages, then start a Java game process. The launcher’s presence therefore marks a software-management capability; it does not identify a particular Minecraft instance or mod. [Official product](https://prismlauncher.org/) (First party); [Flathub package](https://flathub.org/apps/org.prismlauncher.PrismLauncher) (Third party).

## Operating system support

- **Windows:** Official desktop release; no Windows executable is asserted here. [Vendor source](https://prismlauncher.org/download/) (first-party).
- **macOS:** Official macOS build; upstream CMake specifies native executable and a current upstream issue records the installed app path. [Vendor source](https://prismlauncher.org/download/) (first-party).
- **Linux:** Reviewed Flathub package and executable. [Store source](https://flathub.org/apps/org.prismlauncher.PrismLauncher) (third-party).

## Endpoint footprint

**macOS inventory.** The upstream [CMake layout](https://github.com/PrismLauncher/PrismLauncher/blob/develop/CMakeLists.txt) names the macOS executable `prismlauncher`. A [2026 issue crash report](https://github.com/PrismLauncher/PrismLauncher/issues/5757) records `/Applications/Prism Launcher.app/Contents/MacOS/prismlauncher`. An older report uses `PrismLauncher.app` without the space; the listed path is observed for one release and is context only, while the process name is the broader Mac indicator.

The project-maintained Flatpak manifest renames the compiled `prismlauncher` executable to `/app/bin/prismrun` and installs `/app/bin/prismlauncher` as a wrapper. The wrapper executes `/app/bin/prismrun`. Detection targets the compiled image; Java processes and per-instance directories need separate analysis. The reviewed Linux process is `prismrun` and its executable path is `/app/bin/prismrun`. [Endpoint evidence](https://github.com/PrismLauncher/flatpak/blob/main/org.prismlauncher.PrismLauncher.yml) (First party). No Windows or macOS process or path is inferred from this Linux package.

## Network telemetry

Account login, instance metadata, and mod downloads use multiple services controlled by Minecraft and mod repositories. No fixed Prism-specific domain was verified as a reliable runtime indicator. Attribute traffic through the launcher process tree and configured instance source.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **Prism Launcher Contributors** from the [store listing](https://flathub.org/apps/org.prismlauncher.PrismLauncher) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

Prism Launcher is an open-source contributor project rather than a verified incorporated supplier in this review. Its official website provides current releases and iconography. A defensible founding location and corporate country were not established from project-scoped documentation.

## Analyst notes

The `prismlauncher` wrapper path is not the main compiled process. Use `prismrun` and the Flatpak app ID for presence; do not classify every Java child as the launcher itself. Generated KQL, Sigma, and LogScale hunts use only the sourced Linux executable identity. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** Imported modpacks and Java dependencies introduce a large third-party code surface, account tokens, and user-controlled downloads. Ask for approved instance sources, mod allowlists, Java update policy, account ownership, sandbox overrides, and removal of cached packages and credentials.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Upstream macOS build executable and layout](https://github.com/PrismLauncher/PrismLauncher/blob/develop/CMakeLists.txt) (First party)
- [Observed current macOS app executable path](https://github.com/PrismLauncher/PrismLauncher/issues/5757) (Third party)
- [Prism Launcher official site](https://prismlauncher.org/) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/org.prismlauncher.PrismLauncher) (Third party)
- [Product and executable evidence](https://github.com/PrismLauncher/flatpak/blob/main/org.prismlauncher.PrismLauncher.yml) (First party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=prism+launcher) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
