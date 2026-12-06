---
title: PPSSPP
slug: ppsspp
category: gaming
summary: PlayStation Portable emulator that runs user-supplied game images on desktop
  systems.
vendor: Henrik Rydgård
website: https://www.ppsspp.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:29:48Z'
supported_os:
- name: Windows
  scope: Official desktop distribution; this profile does not claim Windows binary
    paths.
  source: https://www.ppsspp.org/downloads
  source_party: first-party
- name: macOS
  scope: Official macOS SDL build; upstream owner and build instructions identify PPSSPPSDL as the native executable.
  source: https://www.ppsspp.org/downloads
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub package.
  source: https://flathub.org/apps/org.ppsspp.PPSSPP
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "PPSSPPSDL"
      role: "Official macOS SDL build; upstream owner and build instructions identify PPSSPPSDL as the native executable."
      source: "https://github.com/hrydgard/ppsspp/wiki/Build-instructions/a1ae48416a372e0b99d653630c987fa4cb784401"
      source_party: "first-party"
      detect: true
    paths:
    - value: "/Applications/PPSSPPSDL.app/Contents/MacOS/PPSSPPSDL"
      role: "Upstream owner gives this as an example path, not a verified universal installed location; context only"
      source: "https://github.com/hrydgard/ppsspp/issues/20481"
      source_party: "first-party"
      detect: false
  Linux:
    processes:
    - value: PPSSPPSDL
      role: Main Linux Flatpak process
      source: https://github.com/hrydgard/ppsspp/issues/20475
      source_party: third-party
    paths:
    - value: /app/bin/PPSSPPSDL
      role: Main Linux Flatpak executable image
      source: https://github.com/hrydgard/ppsspp/issues/20475
      source_party: third-party
recent_research: []
---

# PPSSPP

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ppsspp). An exact current NVD CPE for the PPSSPP Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

PPSSPP emulates a Sony PlayStation Portable and loads game images supplied by the user. It renders graphics and audio locally, handles save states, and can support multiplayer or network features depending on configuration. The emulator does not make the provenance or license of imported game content trustworthy. [Official product](https://www.ppsspp.org/) (First party); [Flathub package](https://flathub.org/apps/org.ppsspp.PPSSPP) (Third party).

## Operating system support

- **Windows:** Official desktop distribution; this profile does not claim Windows binary paths. [Vendor source](https://www.ppsspp.org/downloads) (first-party).
- **macOS:** Official macOS SDL build; upstream owner and build instructions identify PPSSPPSDL as the native executable. [Vendor source](https://www.ppsspp.org/downloads) (first-party).
- **Linux:** Reviewed Flathub package. [Store source](https://flathub.org/apps/org.ppsspp.PPSSPP) (third-party).

## Endpoint footprint

**macOS inventory.** Upstream [macOS build instructions](https://github.com/hrydgard/ppsspp/wiki/Build-instructions/a1ae48416a372e0b99d653630c987fa4cb784401) identify the SDL app executable as `PPSSPPSDL`. The project owner gives `/Applications/PPSSPPSDL.app/Contents/MacOS/PPSSPPSDL` as a qualified example in an [issue discussion](https://github.com/hrydgard/ppsspp/issues/20481), so that path is context only; check the installed bundle before using a path match.

The Flathub manifest sets `PPSSPPSDL` as its command. A field crash report in the upstream issue tracker shows `/app/bin/PPSSPPSDL` and the `org.ppsspp.PPSSPP` Flatpak service identity together. No game image filename is promoted to an application indicator because content files are not the executable. The reviewed Linux process is `PPSSPPSDL` and its executable path is `/app/bin/PPSSPPSDL`. [Endpoint evidence](https://github.com/hrydgard/ppsspp/issues/20475) (Third party). No Windows or macOS process or path is inferred from this Linux package.

## Network telemetry

Most local gameplay can be offline. Online play and update checks can create traffic to user-selected or community infrastructure. No stable runtime domain was verified for a high-confidence presence search; correlate connections to `PPSSPPSDL` and its Flatpak identity.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **Henrik Rydgård** from the [store listing](https://flathub.org/apps/org.ppsspp.PPSSPP) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

The project site names Henrik Rydgård as founder and has a November 2012 announcement of its open-source release. The founder’s separate company must not be assumed to be the package publisher. Flathub and the project site provide the PPSSPP icon; project country of origin was not established here.

## Analyst notes

The process and path identify the Linux Flatpak build, not a particular game. Review game file hashes and legal provenance separately if an endpoint investigation depends on the loaded content. Generated KQL, Sigma, and LogScale hunts use only the sourced Linux executable identity. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** Emulators can load untrusted game images and use optional network play. Ask for software-use approval, content licensing, approved image sources, update and patch ownership, network feature settings, save-data handling, and whether consumer gaming is appropriate on managed devices.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Upstream macOS SDL build instructions](https://github.com/hrydgard/ppsspp/wiki/Build-instructions/a1ae48416a372e0b99d653630c987fa4cb784401) (First party)
- [Maintainer macOS executable-path example](https://github.com/hrydgard/ppsspp/issues/20481) (First party)
- [PPSSPP official site](https://www.ppsspp.org/) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/org.ppsspp.PPSSPP) (Third party)
- [Product and executable evidence](https://github.com/hrydgard/ppsspp/issues/20475) (Third party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ppsspp) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
- [PPSSPP open-source announcement](https://dev.ppsspp.org/news/ppsspp-open-sourced/) (First party)
