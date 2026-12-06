---
title: Pinta
slug: pinta
category: graphics
summary: Cross-platform raster image editor for drawing, layers, adjustments, and effects.
vendor: PintaProject community
website: https://www.pinta-project.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:12:59Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://github.com/PintaProject/Pinta/blob/3.1.2/readme.md
  source_party: first-party
- name: macOS
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://github.com/PintaProject/Pinta/blob/3.1.2/readme.md
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.github.PintaProject.Pinta
  source_party: third-party
indicators:
  binaries:
  - value: Pinta.exe
    role: Upstream Inno Setup installer launch target; verify installed package
    source: https://github.com/PintaProject/Pinta/blob/3.1.2/installer/windows/installer.iss
    source_party: first-party
    detect: false
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: pinta
      role: Reviewed Flathub launch process
      source: https://github.com/PintaProject/Pinta/blob/3.1.2/installer/linux/pinta.in
      source_party: first-party
      command_line_marker: /app/lib/pinta/Pinta.dll
    paths:
    - value: /app/bin/pinta
      role: Reviewed Flathub launch executable image
      source: https://github.com/PintaProject/Pinta/blob/3.1.2/installer/linux/pinta.in
      source_party: first-party
    - value: ~/.var/app/com.github.PintaProject.Pinta/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: Pinta
      role: Upstream DMG bundle executable
      source: https://github.com/PintaProject/Pinta/blob/3.1.2/installer/macos/build_installer.sh
      source_party: first-party
      detect: false
    paths: []
recent_research: []
---

# Pinta

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pinta). No exact current NVD CPE was returned for the reviewed Pinta product search; similar names and dependencies are excluded.

## Application brief

Pinta is a C#/GTK raster image editor inspired by Paint.NET. It offers brushes and shapes, layer editing, image adjustments, effects, and undo history. The reviewed com.github.PintaProject.Pinta Flatpak builds upstream tag 3.1.2 and runs /app/bin/pinta, an upstream shell launcher which execs the .NET runtime with /app/lib/pinta/Pinta.dll. On Linux the shell or dotnet interpreter may be the process image, so the product-specific command-line marker is the assembly path. The Flatpak is one distribution channel; upstream documents Windows and macOS builds separately. [Official product](https://www.pinta-project.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.github.PintaProject.Pinta) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://github.com/PintaProject/Pinta/blob/3.1.2/readme.md) (first-party).
- **macOS:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://github.com/PintaProject/Pinta/blob/3.1.2/readme.md) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.github.PintaProject.Pinta) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.github.PintaProject.Pinta/blob/master/com.github.PintaProject.Pinta.yaml) declares `pinta` as its launch command. The Linux process inventory includes `pinta`, with executable path `/app/bin/pinta`. The Flatpak per-app data and configuration root is `~/.var/app/com.github.PintaProject.Pinta/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **macOS context path:** `/Applications/Pinta.app/Contents/MacOS/Pinta` — Expected when the upstream Pinta.app bundle is copied to Applications; user-selected location may differ [Source](https://github.com/PintaProject/Pinta/blob/3.1.2/installer/macos/build_installer.sh) (First party).

## Network telemetry

The Flathub manifest grants network access for the optional add-ins repository. Upstream tag 3.1.2 registers Pinta Community Addins manifests at http://pintaproject.github.io/Pinta-Community-Addins/repository/Linux/main.mrep and /All/main.mrep; Windows and macOS use corresponding platform paths. The literal source URLs use HTTP, so verify redirect/TLS behavior and repository integrity in an approved test environment before trusting add-in acquisition. Upstream says Pinta does not transfer information to networked systems unless requested by a user or administrator. Image files opened from remote mounts and manually installed add-ins can produce other destinations; none is a fixed Pinta telemetry endpoint.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Jonathan Pobst** [on the package listing](https://flathub.org/apps/com.github.PintaProject.Pinta) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint. The [upstream macOS build script](https://github.com/PintaProject/Pinta/blob/3.1.2/installer/macos/build_installer.sh) names Developer ID Application: Cameron White (D5G6C56TBH); the [upstream README](https://github.com/PintaProject/Pinta/blob/3.1.2/readme.md) credits SignPath Foundation for Windows signing. These channel-specific names are not a verified signer for the Linux Flatpak.

## Company and iconography

Jonathan Pobst began Pinta in 2010; the open-source project is now maintained by the PintaProject community. The project README documents icon assets from Paint.NET, Silk, Fugue, and contributors. It also credits SignPath Foundation for Windows signing, while the macOS build script identifies Cameron White as Developer ID Application signer. Neither credit establishes a corporate headquarters or signer for the reviewed Linux Flatpak. [History source](https://github.com/PintaProject/Pinta/blob/3.1.2/readme.md) (First Party). [Flathub package and icon](https://flathub.org/apps/com.github.PintaProject.Pinta) (Third party).

## Analyst notes

Exact chart identity is com.github.PintaProject.Pinta. Manifest command pinta plus upstream Makefile/install.proj and installer/linux/pinta.in establish /app/bin/pinta and /app/lib/pinta/Pinta.dll. A process event may identify sh or dotnet; use the unique launcher basename or the full assembly command-line marker, never generic dotnet. Pinta originated with Jonathan Pobst in 2010; the current PintaProject community is not a verified incorporated vendor and a country of origin was not established. The upstream README credits Windows signing to SignPath Foundation; the tag 3.1.2 macOS installer script names Developer ID Application: Cameron White (D5G6C56TBH). Those claims are channel-specific and no signer was verified for this Flatpak. NVD exact Pinta CPE and CVE keyword searches returned zero on 2026-12-06. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review image-file intake and sensitive image retention, add-in publisher approval, add-in update provenance, and the code's HTTP add-in manifest URLs. Add-ins can extend the editor and should be treated as separately trusted code. The Linux Flatpak can read or write common desktop, document, download, picture, public-share, and template directories and /run/media, and can access GVfs and DRI; assess removable media and network share handling. For Windows/macOS procurement, check actual signed release artifacts against the documented signing channels, not the Linux Flatpak identity.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:12:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Pinta Flathub package and icon](https://flathub.org/apps/com.github.PintaProject.Pinta) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.github.PintaProject.Pinta/blob/master/com.github.PintaProject.Pinta.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/PintaProject/Pinta/blob/3.1.2/installer/linux/pinta.in) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/PintaProject/Pinta/blob/3.1.2/readme.md) (First party)
- [Publisher or project history](https://github.com/PintaProject/Pinta/blob/3.1.2/readme.md) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pinta) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
