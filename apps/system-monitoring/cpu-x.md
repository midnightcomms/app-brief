---
title: CPU-X
slug: cpu-x
category: system-monitoring
summary: Linux CPU and hardware inventory utility with graphical and terminal interfaces.
vendor: The Tumultuous Unicorn of Darkness
website: https://thetumultuousunicornofdarkness.github.io/CPU-X/
chart_aliases:
- source_type: linux
  source_id: io.github.thetumultuousunicornofdarkness.cpu-x
  name: CPU-X
  identity_source: https://flathub.org/apps/io.github.thetumultuousunicornofdarkness.cpu-x
  corroboration_source: https://github.com/TheTumultuousUnicornOfDarkness/CPU-X/blob/master/src/CMakeLists.txt
  scope_note: Exact stable Flathub io.github.thetumultuousunicornofdarkness.cpu-x package. Distribution and other
    release channels need separate endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact io.github.thetumultuousunicornofdarkness.cpu-x Flathub desktop Flatpak; other packaging can use different
    executable paths.
  source: https://flathub.org/apps/io.github.thetumultuousunicornofdarkness.cpu-x
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: cpu-x
      role: CPU-X image; require exact Flatpak launcher marker because the short name can collide
      source: https://github.com/flathub/io.github.thetumultuousunicornofdarkness.cpu-x/blob/master/io.github.thetumultuousunicornofdarkness.cpu-x.yaml
      source_party: third-party
      command_line_marker: /app/bin/cpu-x
      require_marker: true
    paths:
    - value: /app/bin/cpu-x
      role: Exact Flatpak launch image path; upstream CMake install rule establishes bin placement, so use it only with the guarded process
      source: https://github.com/flathub/io.github.thetumultuousunicornofdarkness.cpu-x/blob/master/io.github.thetumultuousunicornofdarkness.cpu-x.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/io.github.thetumultuousunicornofdarkness.cpu-x/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# CPU-X

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CPU-X). The reviewed NVD search returned no exact current CPE for CPU-X scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/io.github.thetumultuousunicornofdarkness.cpu-x) and [exact package manifest](https://github.com/flathub/io.github.thetumultuousunicornofdarkness.cpu-x/blob/master/io.github.thetumultuousunicornofdarkness.cpu-x.yaml) establish the Linux desktop product identity. CPU-X reports CPU, motherboard, memory, system, and graphics information through a graphical interface, terminal interface, or dump mode. The exact ranked product is the Flathub `io.github.thetumultuousunicornofdarkness.cpu-x` build; CPU-Z and other hardware tools are different products.

## Operating system support

This card covers the **Linux** desktop Flatpak `io.github.thetumultuousunicornofdarkness.cpu-x`. The [package listing](https://flathub.org/apps/io.github.thetumultuousunicornofdarkness.cpu-x) and [manifest](https://github.com/flathub/io.github.thetumultuousunicornofdarkness.cpu-x/blob/master/io.github.thetumultuousunicornofdarkness.cpu-x.yaml) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The package manifest declares the exact app ID and command `cpu-x`. The upstream CMake rule installs the `cpu-x` target into the configured bindir, which is `/app/bin` in this Flatpak build. The manifest also discusses an optional `cpu-x-daemon` privileged helper for additional hardware data; that helper is not sufficient to identify the app alone and is not an automatic selector here. Because `cpu-x` is short, the process selector requires the exact `/app/bin/cpu-x` command-line marker. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/io.github.thetumultuousunicornofdarkness.cpu-x/`; that folder is context rather than an executable indicator.

## Network telemetry

The primary purpose is local hardware inspection, not cloud synchronization. The manifest and product documentation did not establish a stable vendor endpoint. Network observations should be attributed by process and user action rather than the hardware vendor names CPU-X displays.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/io.github.thetumultuousunicornofdarkness.cpu-x/blob/master/io.github.thetumultuousunicornofdarkness.cpu-x.yaml) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

CPU-X is an open-source project associated with The Tumultuous Unicorn of Darkness. The project page and Flathub listing show its CPU-themed icon. A separate incorporated publisher, founding date, and country were not corroborated.

## Analyst notes

Use the exact Flatpak ID `io.github.thetumultuousunicornofdarkness.cpu-x` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Hardware inventory can expose processor model, serial-like device details, and configuration relevant to asset tracking. Optional privileged collection increases host access.

**Questions and evidence to request.** Record whether privileged helper use is approved, the purpose of inventory export, who can read collected hardware data, Flatpak permissions, package provenance, update owner, and data retention.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://thetumultuousunicornofdarkness.github.io/CPU-X/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/io.github.thetumultuousunicornofdarkness.cpu-x) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/io.github.thetumultuousunicornofdarkness.cpu-x/blob/master/io.github.thetumultuousunicornofdarkness.cpu-x.yaml) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/TheTumultuousUnicornOfDarkness/CPU-X/blob/master/src/CMakeLists.txt) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/TheTumultuousUnicornOfDarkness/CPU-X/blob/master/src/CMakeLists.txt) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
