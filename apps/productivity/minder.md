---
title: Minder
slug: minder
category: productivity
summary: Linux mind-map editor for structured thoughts, notes, tasks, and exports.
vendor: Trevor Williams
website: https://github.com/phase1geo/Minder
updated: '2026-12-06'
updated_utc: '2026-12-06T18:13:40Z'
supported_os:
- name: Linux
  scope: Native desktop application; this profile covers its Flathub package.
  source: https://flathub.org/apps/io.github.phase1geo.minder
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: io.github.phase1geo.minder
      role: Main Linux Flatpak process
      source: https://github.com/phase1geo/Minder/blob/master/app
      source_party: first-party
    paths:
    - value: /app/bin/io.github.phase1geo.minder
      role: Main Linux Flatpak executable image
      source: https://github.com/phase1geo/Minder/blob/master/app
      source_party: first-party
recent_research: []
---

# Minder

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=minder). An exact current NVD CPE for the Minder Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

Minder builds node-and-connection mind maps rather than a synchronized browser workspace. Its editor supports notes and task state within maps and exports diagrams for sharing. Opening an imported map brings untrusted document content into a local GUI process. [Official product](https://github.com/phase1geo/Minder) (First party); [Flathub package](https://flathub.org/apps/io.github.phase1geo.minder) (Third party).

## Operating system support

- **Linux:** Native desktop application; this profile covers its Flathub package. [Store source](https://flathub.org/apps/io.github.phase1geo.minder) (third-party).

## Endpoint footprint

The project-maintained development script launches the Flathub build under a debugger with the exact image path `/app/bin/io.github.phase1geo.minder`. The `io.github` namespace matters: older releases used `com.github.phase1geo.minder`, so historical telemetry may need a separate identity review. A generic `minder` filename is too ambiguous for a product detector. The reviewed Linux process is `io.github.phase1geo.minder` and its executable path is `/app/bin/io.github.phase1geo.minder`. [Endpoint evidence](https://github.com/phase1geo/Minder/blob/master/app) (First party). No Windows or macOS process or path is inferred from this Linux package.

## Network telemetry

Editing a local map does not establish a required service connection. Export, links, and updates may create separate traffic, but no stable first-party runtime hostname was verified for this Linux build. Correlate network events to the Flatpak instance and destination before attributing them to Minder.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **Trevor Williams** from the [store listing](https://flathub.org/apps/io.github.phase1geo.minder) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

Flathub lists Trevor Williams as developer; the project repository is maintained under `phase1geo`. The project start date and country of origin were not established from product-scoped evidence. The icon shown in the Flathub listing is a product identifier, but visual similarity alone cannot prove package identity.

## Analyst notes

The supported detection is the current Flatpak executable path and process name. Check the Flatpak application ID and deployed revision before treating a hit as installed software; a copied binary or renamed file can match the same name. Generated KQL, Sigma, and LogScale hunts use only the sourced Linux executable identity. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** Untrusted mind-map files and outbound exports may contain business plans or credentials. Request a file-format handling assessment, approved import sources, update owner, data retention policy, and whether diagrams are allowed to leave the managed endpoint.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Minder official site](https://github.com/phase1geo/Minder) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/io.github.phase1geo.minder) (Third party)
- [Product and executable evidence](https://github.com/phase1geo/Minder/blob/master/app) (First party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=minder) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
