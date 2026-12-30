---
title: WSL UI
slug: wsl-ui
category: developer-tools
summary: Windows desktop manager for WSL distributions, backups, virtual disks, settings, terminals, and container-image imports.
vendor: Octasoft Ltd
website: https://wsl-ui.octasoft.co.uk/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:50:32Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9P8548KNJ2M9 is an OctasoftLtd.wslui Windows.Desktop package. WSL instances that it manages are Linux environments, not a native Linux build of WSL UI.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9P8548KNJ2M9?market=US&languages=en-US
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: wsl-ui.exe
    role: Executable named in the vendor's Store MSIX AppxManifest.xml for OctasoftLtd.wslui
    source: https://wsl-ui.octasoft.co.uk/blog/building-wsl-ui-microsoft-store
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\OctasoftLtd.wslui_
    role: Version-independent Microsoft Store package prefix derived from the vendor's exact MSIX identity; verify installed path and version
    source: https://wsl-ui.octasoft.co.uk/blog/building-wsl-ui-microsoft-store
    source_party: first-party
  domains: []
  certificates: []
recent_research: []
---

# WSL UI

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WSL%20UI). The live NVD CPE keyword search returned no exact Octasoft WSL UI CPE; Windows Subsystem for Linux and guest distribution issues are separate component scopes.

## Application brief

[WSL UI](https://wsl-ui.octasoft.co.uk/) is a Tauri and React desktop interface for managing Windows Subsystem for Linux distributions. Its [user guide](https://wsl-ui.octasoft.co.uk/docs/user-guide) describes starting and stopping distributions, installing from the Store or container images, export/import/clone operations, virtual-disk management, editing `.wslconfig` and `wsl.conf`, and launching terminals or configured IDEs. It can also start an RDP client for a distro running xrdp. The ranked [Store item 9P8548KNJ2M9](https://www.microsoft.com/en-us/p/wsl-ui/9p8548knj2m9) is this Octasoft desktop product, not the built-in `wsl.exe` component or another WSL dashboard.

## Operating system support

The product is a native **Windows** application that controls WSL on Windows 10/11. The [vendor's Store package manifest](https://wsl-ui.octasoft.co.uk/blog/building-wsl-ui-microsoft-store) targets `Windows.Desktop`. A Linux distribution managed inside WSL is an operating environment under the tool, not a Linux build of WSL UI. The vendor also offers direct installers, which may have a different installation path from the Store package.

## Endpoint footprint

Octasoft's [MSIX packaging write-up](https://wsl-ui.octasoft.co.uk/blog/building-wsl-ui-microsoft-store) publishes an `AppxManifest.xml` excerpt with identity `OctasoftLtd.wslui`, `Executable="wsl-ui.exe"`, `EntryPoint="Windows.FullTrustApplication"`, and `runFullTrust`. Microsoft's [catalog record for the exact chart item](https://displaycatalog.mp.microsoft.com/v7.0/products/9P8548KNJ2M9?market=US&languages=en-US) independently lists the same package identity. The generated process hunt requires `wsl-ui.exe` under the version-independent `C:\Program Files\WindowsApps\OctasoftLtd.wslui_` prefix. That path is derived from the MSIX identity and standard Store layout; obtain the exact installed version and path before concluding that a hit belongs to the current Store build. Child `wsl.exe`, `wslhost.exe`, terminal, IDE, or RDP processes are contextual and are not unique WSL UI selectors.

## Network telemetry

The [user guide](https://wsl-ui.octasoft.co.uk/docs/user-guide) documents optional distribution installation from Microsoft Store, Linux Containers, OCI registries, and direct rootfs downloads. Destinations depend on the selected source and may be contacted by Windows, WSL, container tooling, or a spawned browser, so there is no app-exclusive hostname detector. Look for guarded WSL UI execution paired with `wsl.exe` commands, newly registered distributions, downloaded images, or exports to `.tar` files.

## Signing certificates

The vendor names **Octasoft Ltd** as `PublisherDisplayName` in its MSIX manifest and states that Microsoft signs the Store submission after certification. That does not establish a current leaf signing certificate subject, serial, or hash on an endpoint. Validate the installed package signature, package family, and image before adding a signer selector.

## Company and iconography

The [product About page](https://wsl-ui.octasoft.co.uk/about) identifies Octasoft Ltd as a software company in the **United Kingdom** and says WSL UI is GPL-3.0 licensed. A legal-entity founding year was not established in reviewed evidence, so the catalog should not infer it from the project's launch date. The [vendor's MSIX write-up](https://wsl-ui.octasoft.co.uk/blog/building-wsl-ui-microsoft-store) shows the Store, taskbar, and Start menu assets sized for Microsoft's tiles; branding is useful for visual recognition but not binary authentication.

## Analyst notes

WSL UI can make changes with broad operational effects: it can clone, move, delete, import, and export Linux environments and launch associated tools. A hit to its guarded process establishes presence, not that a distribution was accessed or exported. Review user, command line, WSL distribution events, image download source, `.tar` output location, and parent/child lineage before assigning activity to a particular task.

## TPRM intake considerations

**Potential risk.** The tool can export full Linux filesystems, import untrusted container/rootfs images, change WSL configuration, and invoke terminals or IDEs. WSL may access Windows files, credentials, and corporate networks under user or service permissions. App updates and third-party image sources require provenance review.

**Questions and evidence to request.** Confirm approved users and distributions, container registry and rootfs source allowlists, export/backup storage, privileged operations, file-system sharing, logging, inventory of WSL guests, patch ownership for both host and guest, package signature verification, update channel, and removal of exported images at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:46:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No dated security or malware research story from the past six months was verified for this exact Octasoft WSL UI application. Research about WSL as a platform or a similarly named dashboard is a separate scope.

## Sources

- [Microsoft Store catalog item 9P8548KNJ2M9](https://displaycatalog.mp.microsoft.com/v7.0/products/9P8548KNJ2M9?market=US&languages=en-US) (Third party; exact Windows package identity; reviewed 2026-12-29 UTC)
- [Vendor's MSIX packaging and manifest write-up](https://wsl-ui.octasoft.co.uk/blog/building-wsl-ui-microsoft-store) (First party; executable, Store identity, target OS, icon assets; reviewed 2026-12-29 UTC)
- [WSL UI user guide](https://wsl-ui.octasoft.co.uk/docs/user-guide) (First party; application functions; reviewed 2026-12-29 UTC)
- [Octasoft About page](https://wsl-ui.octasoft.co.uk/about) (First party; company and license; reviewed 2026-12-29 UTC)
