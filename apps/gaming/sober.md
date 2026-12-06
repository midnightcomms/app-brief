---
title: Sober
slug: sober
category: gaming
summary: Unofficial Linux runtime that runs the Android Roblox client inside a specialized
  Flatpak environment.
vendor: Sober project
website: https://sober.vinegarhq.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T14:29:44Z'
supported_os:
- name: Linux
  scope: Linux desktop Flatpak on x86-64 with kernel 5.11 or later; the vendor does
    not support ARM devices.
  source: https://vinegarhq.org/Sober/Installation.html
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: sober.vinegarhq.org
    role: Release artifact host in the Flathub manifest; context only, not a verified
      runtime destination
    source: https://github.com/flathub/org.vinegarhq.Sober/blob/24a0e0c4d7bfb0696f93af71ce075b32717b26f1/org.vinegarhq.Sober.yml
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: sober
      role: Main Flatpak runtime executable
      source: https://github.com/flathub/org.vinegarhq.Sober/blob/24a0e0c4d7bfb0696f93af71ce075b32717b26f1/org.vinegarhq.Sober.yml
      source_party: third-party
    - value: sober_services
      role: Bundled Sober service executable; launch frequency and role require endpoint
        confirmation
      source: https://github.com/flathub/org.vinegarhq.Sober/blob/24a0e0c4d7bfb0696f93af71ce075b32717b26f1/org.vinegarhq.Sober.yml
      source_party: third-party
    paths:
    - value: /app/bin/sober
      role: Main Flatpak executable installed by the package manifest
      source: https://github.com/flathub/org.vinegarhq.Sober/blob/24a0e0c4d7bfb0696f93af71ce075b32717b26f1/org.vinegarhq.Sober.yml
      source_party: third-party
    - value: /app/bin/sober_services
      role: Service executable installed by the package manifest
      source: https://github.com/flathub/org.vinegarhq.Sober/blob/24a0e0c4d7bfb0696f93af71ce075b32717b26f1/org.vinegarhq.Sober.yml
      source_party: third-party
recent_research: []
---

# Sober

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VinegarHQ+Sober). No exact NVD CPE for the VinegarHQ Sober Linux runtime was returned by the reviewed search; the Roblox Android client is a separate product.

## Application brief

[Sober](https://sober.vinegarhq.org/) is an unofficial Linux runtime for the Android Roblox client. It bridges that client to native Linux libraries inside a Flatpak sandbox; it is not the Roblox Studio client. On first launch, Sober can obtain the Roblox application bundle automatically or accept a user supplied APK. The [project FAQ](https://vinegarhq.org/Sober/FAQ/index.html) says the Sober runtime is closed source and distributed through Flatpak. These facts matter for intake because both the runtime and the Roblox client contribute code and data flows.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/org.vinegarhq.Sober/blob/24a0e0c4d7bfb0696f93af71ce075b32717b26f1/org.vinegarhq.Sober.yml) (Third party) identifies the app ID `org.vinegarhq.Sober`, sets `sober` as the launch command, and installs both `sober` and `sober_services` into `/app/bin/`. The Linux executable paths are therefore `/app/bin/sober` and `/app/bin/sober_services` inside the Flatpak environment. The manifest also bundles shared libraries, which are not separate process indicators. Confirm the Flatpak app ID, release, file hash, and process tree; a matching basename alone is weak attribution. The [project FAQ](https://vinegarhq.org/Sober/FAQ/index.html) documents `~/.var/app/org.vinegarhq.Sober/config/sober/config.json` as a user configuration file; treat this as a per-user data path, not a stable executable path.

## Operating system support

The [installation guide](https://vinegarhq.org/Sober/Installation.html) (First party) specifies Linux kernel 5.11 or later and an x86-64 CPU with SSE4.1; SSE4.2 is recommended for the Roblox APK. ARM builds are not currently supported. Windows and macOS Roblox clients are separate products, not Sober installations.

## Network telemetry

The [Flathub manifest](https://github.com/flathub/org.vinegarhq.Sober/blob/24a0e0c4d7bfb0696f93af71ce075b32717b26f1/org.vinegarhq.Sober.yml) names `sober.vinegarhq.org` as a release artifact source. That host is context for package delivery, not a reliable indicator of interactive Sober use, so it is excluded from generated network filters. The [installation guide](https://vinegarhq.org/Sober/Installation.html) describes optional automatic Roblox APK acquisition; runtime connections depend on the Roblox account, game, and deployment. No stable product-specific destination list was verified in this review. For a hunt, join process and network events by device, process, timestamp, and package context, then inspect observed destinations.

## Signing certificates

No Windows or macOS binary belongs to this Linux-only profile. A product-specific code-signing certificate subject, serial, and fingerprint for `sober` were not established. Verify the Flatpak remote and installed package integrity independently; do not interpret an absent certificate inventory as an unsigned binary finding.

## Company and iconography

The [Sober repository](https://github.com/vinegarhq/sober) (First party) was created in 2024 and identifies VinegarHQ as the project home; this is a community software project rather than a verified incorporated vendor. Its country of origin was not established from product-scoped public evidence. The [Flathub manifest](https://github.com/flathub/org.vinegarhq.Sober/blob/24a0e0c4d7bfb0696f93af71ce075b32717b26f1/org.vinegarhq.Sober.yml) (Third party) installs the product's `sober.svg` icon at `/app/share/icons/hicolor/scalable/apps/org.vinegarhq.Sober.svg`. Review that asset and current Flathub listing for iconography; this catalog does not redistribute it.

## Analyst notes

Sober may be a legitimate personal gaming application on a Linux workstation, but its presence on a managed endpoint should be checked against approved software and acceptable-use policy. The [project notice](https://sober.vinegarhq.org/notice.txt) calls it an experimental, unofficial runtime and explains that users obtain Roblox binaries themselves. Separate the Sober package, the Roblox APK, and any manually sourced APK mirror when investigating provenance. Do not infer malware from a process name or from the project's unofficial status.

## TPRM intake considerations

**Potential risk.** The runtime runs a third-party game client and can access a Roblox account and user content. The [project FAQ](https://vinegarhq.org/Sober/FAQ/index.html) says Sober is closed source and unofficial; the [notice](https://sober.vinegarhq.org/notice.txt) frames it as experimental software for personal use. Enterprise deployment and support rights therefore require explicit legal and security review.

**Questions and evidence to request.**

- Identify the software owner, approved purpose, devices, users, and whether use on organization assets is permitted by the Sober license, Roblox terms, and acceptable-use policy.
- Document the Flatpak remote, package update mechanism, artifact integrity, and whether Roblox APKs are obtained automatically or from a named mirror. Validate the APK signature and record provenance before deployment.
- Map account identifiers, session data, gameplay content, diagnostics, and any data sent to Sober or Roblox services. Obtain the current privacy notice, retention terms, and incident contact; unresolved items should remain open intake questions.
- Confirm sandbox permissions, local file access, security update cadence, vulnerability reporting, and rollback or removal procedures. Require a plan for revoking accounts and clearing cached data on offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published within the reviewed six-month window was verified for this profile. This is a search disposition, not a safety verdict.

## Sources

- [Sober product site](https://sober.vinegarhq.org/) (First party)
- [Installation requirements and APK workflow](https://vinegarhq.org/Sober/Installation.html) (First party)
- [Project FAQ](https://vinegarhq.org/Sober/FAQ/index.html) (First party)
- [Project legal notice](https://sober.vinegarhq.org/notice.txt) (First party)
- [Pinned Flathub manifest](https://github.com/flathub/org.vinegarhq.Sober/blob/24a0e0c4d7bfb0696f93af71ce075b32717b26f1/org.vinegarhq.Sober.yml) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VinegarHQ+Sober) (Third party)
