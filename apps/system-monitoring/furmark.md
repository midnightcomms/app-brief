---
title: FurMark
slug: furmark
category: system-monitoring
summary: GPU benchmark and stress-testing tool with OpenGL and Vulkan workloads.
vendor: Geeks3D
website: https://geeks3d.com/furmark/
chart_aliases:
- source_type: linux
  source_id: com.geeks3d.furmark
  name: FurMark
  identity_source: https://flathub.org/apps/com.geeks3d.furmark
  corroboration_source: https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml
  scope_note: Exact Flathub com.geeks3d.furmark desktop Flatpak. Other channels require a separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub com.geeks3d.furmark desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/com.geeks3d.furmark
  source_party: third-party
- name: Windows
  scope: FurMark 2 Windows distribution; no Windows endpoint selector reviewed here.
  source: https://www.gpumagick.com/about/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: FurMark_GUI
      role: Exact Flatpak launch command and packaged GUI image
      source: https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml
      source_party: third-party
    - value: furmark
      role: Benchmark backend image linked by package manifest
      source: https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml
      source_party: third-party
    paths:
    - value: /app/furmark/FurMark_GUI
      role: Packaged vendor GUI executable copied to /app/furmark
      source: https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml
      source_party: third-party
    - value: /app/furmark/furmark
      role: Packaged benchmark backend copied to /app/furmark
      source: https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml
      source_party: third-party
    - value: /app/bin/FurMark_GUI
      role: Manifest symlink to GUI image; context only
      source: https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml
      source_party: third-party
      detect: false
    - value: /app/bin/furmark
      role: Manifest symlink to backend image; context only
      source: https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/com.geeks3d.furmark/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# FurMark

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FurMark). The reviewed NVD search returned no exact current CPE for FurMark scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[FurMark](https://geeks3d.com/furmark/) is a GPU stress test and benchmark for OpenGL and Vulkan. The [Flathub manifest](https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml) packages a Geeks3D download archive and links both its GUI and benchmark backend. A benchmark can create sustained high GPU and thermal load; process presence is not evidence of compromise.

## Operating system support

This card covers the **Linux** Flathub package `com.geeks3d.furmark`. [The listing](https://flathub.org/apps/com.geeks3d.furmark) and [manifest](https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml) establish the package and delivery channel.  [Windows](https://www.gpumagick.com/about/) is also an upstream-supported desktop/server distribution, but its executable and path are not an active detector here.

## Endpoint footprint

The manifest copies the vendor archive under `/app/furmark` and links `/app/furmark/FurMark_GUI` to `/app/bin/FurMark_GUI` and `/app/furmark/furmark` to `/app/bin/furmark`. The GUI is the Flatpak command; include both GUI and backend image names while requiring package path or ref for attribution. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

## Network telemetry

The manifest grants shared network access and the Flathub description says results can be uploaded to an online database. No unique upload host was verified from the package. Review process-linked connections and whether benchmark submission was enabled.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

Geeks3D publishes FurMark and its branded flame/donut stress-test icon. The Flathub listing identifies Geeks3D, but a legal entity, founding year, and country were not verified in this review.

## Analyst notes

Correlate execution with support or hardware diagnostics. Alerting on load alone can confuse authorized stress tests with cryptomining or hardware faults.

## TPRM intake considerations

**Potential risk.** Long stress runs can cause thermal throttling, instability, power draw, or service interruption; uploaded results may reveal device characteristics.

**Questions and evidence to request.** Confirm authorized test duration, device cooling and warranty policy, result upload setting, telemetry retention, hardware approval, and who is permitted to run benchmarks.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://geeks3d.com/furmark/) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/com.geeks3d.furmark) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/com.geeks3d.furmark/blob/master/com.geeks3d.furmark.yml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://geeks3d.com/furmark/) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Geeks3D related project platform description](https://www.gpumagick.com/about/) (First party; FurMark 2 Windows and Linux availability; reviewed 2026-12-28 UTC)
