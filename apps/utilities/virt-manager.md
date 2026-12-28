---
title: Virtual Machine Manager
slug: virt-manager
category: utilities
summary: Linux graphical management console for KVM, Xen and LXC hosts through libvirt.
vendor: Virtual Machine Manager contributors
website: https://virt-manager.org/
chart_aliases:
- source_type: linux
  source_id: org.virt_manager.virt-manager
  name: Virtual Machine Manager
  identity_source: https://flathub.org/apps/org.virt_manager.virt-manager
  corroboration_source: https://github.com/flathub/org.virt_manager.virt-manager/blob/master/org.virt_manager.virt-manager.yaml
  scope_note: Exact Flathub org.virt_manager.virt-manager Linux desktop package; no other distribution is implied
    by these endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact org.virt_manager.virt-manager Flathub desktop Flatpak. Other Linux distribution builds can have different
    paths.
  source: https://flathub.org/apps/org.virt_manager.virt-manager
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: python3
      role: Python interpreter executing the Meson-generated virt-manager launcher; require exact script marker
      source: https://github.com/virt-manager/virt-manager/blob/main/scripts/make_bin_wrapper.py
      source_party: first-party
      command_line_marker: /app/bin/virt-manager
      require_marker: true
    paths:
    - value: /app/bin/virt-manager
      role: Meson-installed Python launch script; command-line context only
      source: https://github.com/flathub/org.virt_manager.virt-manager/blob/master/org.virt_manager.virt-manager.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.virt_manager.virt-manager/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Virtual Machine Manager

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:redhat:virt-manager:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=virt-manager). NVD Red Hat virt-manager entry is versioned 2.2.0; it identifies the upstream product, not the current Flatpak build or its exposure.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/org.virt_manager.virt-manager) identifies `org.virt_manager.virt-manager` as a Linux desktop package. [Its package manifest](https://github.com/flathub/org.virt_manager.virt-manager/blob/master/org.virt_manager.virt-manager.yaml) supplies the executable build and launch scope. Virtual Machine Manager administers KVM, Xen and LXC guests through libvirt. It creates or changes virtual machines and devices, starts consoles, and can connect to remote libvirt hosts. The Flatpak includes Python frontend code and libvirt client libraries; it is a management client rather than a hypervisor process itself.

## Operating system support

Verified desktop availability for this product: **Linux**. This card's endpoint selectors cover only the Linux Flathub package `org.virt_manager.virt-manager`. Native builds and alternative Linux package channels need separate executable, path, and signer review before they can generate OS-specific presence detections.

## Endpoint footprint

The exact manifest declares `command: virt-manager` and builds the upstream Meson project. The Meson rule installs the `virt-manager` launcher to its binary directory under `/app`; the launcher generator emits a Python shebang and imports `virtManager.virtmanager`. Detection uses `python3` with `/app/bin/virt-manager` in the command line, avoiding a broad Python-only selector. The Flatpak permits local libvirt sockets, SSH configuration, network, and device access.

Reviewed Linux process or launch evidence: `python3`. Reviewed package paths: `/app/bin/virt-manager`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/org.virt_manager.virt-manager/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

## Network telemetry

Management traffic may be local Unix-domain libvirt sockets or remote libvirt/SSH connections selected by the operator. A generic `virt-manager.org` request is not installation proof. Examine process command line, libvirt URI, target host, user and VM action together.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/org.virt_manager.virt-manager/blob/master/org.virt_manager.virt-manager.yaml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

The Virtual Machine Manager contributors maintain the open-source project and published download site. Its VM-monitor icon is displayed by the Flatpak listing; a separately branded virt-viewer is not the same application. The [Flathub listing](https://flathub.org/apps/org.virt_manager.virt-manager) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** The client can create, start, stop and configure virtual machines and may reach remote hypervisors through SSH. Host files, ISO images, secrets and VM consoles can cross trust boundaries.

**Questions and evidence to request.** Define authorized hypervisors and libvirt URIs, SSH key handling, VM and ISO provenance, privileged group membership, console and clipboard controls, audit trail, and removal of stale remote connections.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-28 through 2026-12-28 UTC and associated with the mapped CPE family; checked 2026-12-28T14:02:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/org.virt_manager.virt-manager) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/org.virt_manager.virt-manager/blob/master/org.virt_manager.virt-manager.yaml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/virt-manager/virt-manager/blob/main/meson.build) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://virt-manager.org/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Upstream launcher generator](https://github.com/virt-manager/virt-manager/blob/main/scripts/make_bin_wrapper.py) (First party; Python shebang and launcher implementation; reviewed 2026-12-28 UTC)
- [Official downloads](https://virt-manager.org/download.html) (First party; Linux distribution channel and release ownership; reviewed 2026-12-28 UTC)
