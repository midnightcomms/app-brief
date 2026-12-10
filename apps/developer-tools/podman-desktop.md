---
title: Podman Desktop
slug: podman-desktop
category: developer-tools
summary: Desktop interface for local container engines, registries, pods, Kubernetes contexts, and extensions.
vendor: Red Hat, Inc.
website: https://podman-desktop.io/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Vendor desktop installer; Podman engine commonly uses a WSL-based machine.
  source: https://podman-desktop.io/docs/installation
  source_party: first-party
- name: macOS
  scope: Vendor DMG or Homebrew cask; Podman engine installation is a separate prerequisite.
  source: https://podman-desktop.io/docs/installation/macos-install
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub package io.podman_desktop.PodmanDesktop, built from upstream v1.31.0.
  source: https://github.com/flathub/io.podman_desktop.PodmanDesktop/blob/master/io.podman_desktop.PodmanDesktop.yml
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: podman-desktop
      role: Electron GUI executable launched by Flathub run.sh
      source: https://github.com/flathub/io.podman_desktop.PodmanDesktop/blob/master/io.podman_desktop.PodmanDesktop.yml
      source_party: third-party
    paths:
    - value: /app/main/podman-desktop
      role: Flathub GUI executable called by the run.sh wrapper
      source: https://github.com/flathub/io.podman_desktop.PodmanDesktop/blob/master/io.podman_desktop.PodmanDesktop.yml
      source_party: third-party
    - value: /app/bin/run.sh
      role: Generic Flatpak launch script; contextual, not a unique process detector
      source: https://github.com/flathub/io.podman_desktop.PodmanDesktop/blob/master/io.podman_desktop.PodmanDesktop.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/io.podman_desktop.PodmanDesktop/
      role: Flatpak per-app data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Podman Desktop

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:linuxfoundation:podman_desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Podman%20Desktop). Exact graphical application family; Podman engine and Red Hat Build product identifiers are separate. Current Flathub version exceeds inspected enumerated CPE versions.

## Application brief

[Podman Desktop](https://podman-desktop.io/features) presents a GUI for container engines, images, registries, pods, volumes, Kubernetes contexts, and extensions. It can pull and push images, start containers or local machines, connect to registries, inspect workloads, and import Docker Desktop extensions. The reviewed Flathub build is the exact [desktop chart package](https://flathub.org/apps/io.podman_desktop.PodmanDesktop), not a generic `podman` CLI installation.

## Operating system support

The [vendor installation guide](https://podman-desktop.io/docs/installation) covers **Windows, macOS, and Linux**. The process and executable path in this brief are specific to the **Linux Flathub** build. Windows and macOS publisher packages are supported products, but their process names and executable paths were not independently verified for this batch; no selectors for those OSes are emitted.

## Endpoint footprint

The [Flathub build manifest](https://github.com/flathub/io.podman_desktop.PodmanDesktop/blob/master/io.podman_desktop.PodmanDesktop.yml) sets Flatpak ID `io.podman_desktop.PodmanDesktop`, creates `/app/main` from the Electron build, and installs `/app/bin/run.sh`. That script launches `/app/main/podman-desktop`; require the latter process and path for the Linux presence hunt. The package grants network access, home-directory access, Podman and Docker socket paths, and desktop secret-service integration. The upstream [settings reference](https://podman-desktop.io/docs/configuration/settings-reference) places `settings.json` under the user's containers configuration tree; this is supporting context, not a process detector.
Podman Desktop also supports **macOS**. This review did not verify a current Mac bundle executable or signing identity, so the macOS footprint remains a research gap and has no generated presence selector.

## Network telemetry

Registry pulls and pushes, image search, Kubernetes connections, extension downloads, and proxy operations connect to administrator or user-selected destinations. A public registry hostname is shared by many tools and does not establish Podman Desktop installation. Correlate observed traffic with `/app/main/podman-desktop`, the container engine process, registry configuration, image digest, and authenticated account. Local container socket access is a more specific risk signal than a domain alone.

## Signing certificates

The Flathub publisher attribution to **Red Hat, Inc.** and the Linux Foundation CPE vendor field are not executable signing-certificate subjects. No current leaf certificate, serial, or fingerprint was verified for the reviewed Linux package; inspect Flatpak remote and commit trust separately. Windows and macOS signer records require their own installed samples.

## Company and iconography

[Red Hat](https://www.redhat.com/en/about) was founded in **1993** in the **United States** and has been part of IBM since 2019. This is the company context for the publisher, not a claim that Podman Desktop existed in 1993. The [product site](https://podman-desktop.io/) shows its container-themed icon and current screenshots; image similarity is weak attribution compared with Flatpak ID and executable path.

## Analyst notes

The `podman` CLI, daemon, virtual machine, and Podman Desktop GUI may be installed independently. A container process or socket alone does not prove the GUI. The Flathub wrapper's generic `run.sh` name is not suitable for an unguarded hunt; use the `podman-desktop` executable path and package identity.

## TPRM intake considerations

**Potential risk.** Users can launch untrusted images, mount host files, access Docker or Podman sockets, authenticate to registries, and install extensions. A local container management UI can bridge developer and production credentials if Kubernetes contexts or registry tokens are present.

**Questions and evidence to request.** Identify approved package source and version, engine and socket privileges, registries and image provenance, extension policy, remote Kubernetes contexts, credential storage, update and vulnerability response, proxy and telemetry settings, audit logs, container cleanup, and offboarding of images, volumes, and tokens.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:56:00Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No verified six-month security story specifically attributed to the reviewed Podman Desktop GUI was linked. [CVE-2026-34045](https://nvd.nist.gov/vuln/detail/CVE-2026-34045) concerns older Podman Desktop versions but was published before this window and is not included in the current count.

## Sources

- [Podman Desktop features](https://podman-desktop.io/features) (First party; reviewed 2026-12-10 UTC)
- [Supported desktop OSes](https://podman-desktop.io/docs/installation) (First party; reviewed 2026-12-10 UTC)
- [Exact Flathub manifest, launch script, permissions, and source version](https://github.com/flathub/io.podman_desktop.PodmanDesktop/blob/master/io.podman_desktop.PodmanDesktop.yml) (Third party; reviewed 2026-12-10 UTC)
- [Settings locations](https://podman-desktop.io/docs/configuration/settings-reference) (First party; reviewed 2026-12-10 UTC)
- [NVD product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Podman%20Desktop) (Third party; reviewed 2026-12-10 UTC)
