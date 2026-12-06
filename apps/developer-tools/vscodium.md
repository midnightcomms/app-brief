---
title: VSCodium
slug: vscodium
category: developer-tools
summary: Community-built, telemetry-disabled binaries of the open-source Visual Studio Code editor.
vendor: VSCodium community
website: https://vscodium.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:05:38Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/VSCodium/vscodium/blob/master/README.md
  source_party: first-party
- name: macOS
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/VSCodium/vscodium/blob/master/README.md
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.vscodium.codium
  source_party: third-party
indicators:
  binaries:
  - value: VSCodium.exe
    role: Upstream-documented Windows installed executable; package-specific install path varies
    source: https://github.com/VSCodium/vscodium/blob/master/docs/troubleshooting.md
    source_party: first-party
    detect: false
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: com.vscodium.codium
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.vscodium.codium/blob/master/com.vscodium.codium.yaml
      source_party: third-party
    paths:
    - value: /app/share/codium/com.vscodium.codium
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.vscodium.codium/blob/master/com.vscodium.codium.yaml
      source_party: third-party
    - value: ~/.var/app/com.vscodium.codium/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: VSCodium
      role: Executable shown in a 2026 project issue for a macOS DMG; confirm the installed release
        before detection
      source: https://github.com/VSCodium/vscodium/issues/2734
      source_party: first-party
      detect: false
    paths: []
recent_research:
- title: Open VSX Registry Stored XSS Enables Supply Chain Attack Against VS Code, Cursor, and
    Windsurf (CVE-2026-13323)
  url: https://cert.ug/node/356
  published_utc: '2026-07-02'
  scope_note: National CERT describes the Open VSX Registry before 1.0.2 and names VSCodium as
    a downstream extension consumer. This is registry and extension supply-chain exposure; it
    does not establish a vulnerable VSCodium executable.
---

# VSCodium

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VSCodium). No exact current NVD CPE was returned for the reviewed VSCodium product search; similar names and dependencies are excluded.

## Application brief

VSCodium uses build scripts to package Microsoft's open-source VS Code repository with its own branding and default configuration. The project says telemetry is disabled, and it selects Open VSX as its default extension registry. The reviewed com.vscodium.codium Flatpak repackages VSCodium Linux .deb release 1.143.17232: it renames the Electron binary to /app/share/codium/com.vscodium.codium and launches it through a same-named IDE Flatpak wrapper. The app edits local and remote workspaces, runs extensions and integrated terminal tasks, and can reach development services configured by a user or extension. [Official product](https://vscodium.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.vscodium.codium) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/VSCodium/vscodium/blob/master/README.md) (first-party).
- **macOS:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/VSCodium/vscodium/blob/master/README.md) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.vscodium.codium) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.vscodium.codium/blob/master/com.vscodium.codium.yaml) declares `com.vscodium.codium` as its launch command. The Linux process inventory includes `com.vscodium.codium`, with executable path `/app/share/codium/com.vscodium.codium`. The Flatpak per-app data and configuration root is `~/.var/app/com.vscodium.codium/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Windows context path:** `C:\Program Files\VSCodium\VSCodium.exe` — Upstream-documented example of all-users Windows installation; verify actual package path [Source](https://github.com/VSCodium/vscodium/blob/master/docs/troubleshooting.md) (First party).
- **macOS context path:** `/Applications/VSCodium.app/Contents/MacOS/VSCodium` — Reported 2026 DMG bundle path; user-selected install location can differ [Source](https://github.com/VSCodium/vscodium/issues/2734) (First party).

## Network telemetry

The Flatpak grants network access. The upstream README identifies open-vsx.org for extension discovery and downloads; VSCodium release downloads are served from GitHub. User-selected Git remotes, remote-development hosts, extension endpoints, and language servers vary by project. Telemetry-disabled branding does not imply zero network traffic. Correlate traffic to the Electron process and installed extensions, then classify Open VSX separately from user-configured development destinations.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The VSCodium team** [on the package listing](https://flathub.org/apps/com.vscodium.codium) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

VSCodium is a community-maintained build project started in 2018, not Microsoft's branded VS Code release. The project credits Jared Reich for its logo, GitHub for release distribution, SignPath Foundation for a Windows signing certificate, and contributor daiyam for a macOS certificate. These credits are channel-specific; they do not establish the signer on this Flatpak. The international contributors do not establish a single corporate headquarters or country of origin. [History source](https://api.github.com/repos/VSCodium/vscodium) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.vscodium.codium) (Third party).

## Analyst notes

Exact chart identity is com.vscodium.codium. The Flathub manifest command is com.vscodium.codium, a wrapper; it repackages the .deb and renames the actual Electron binary to /app/share/codium/com.vscodium.codium. Presence rules use the product-specific binary, while wrapper, host-spawn and terminal children are context. VSCodium upstream supports Windows, macOS and Linux; this exact chart entry is a Linux Flatpak. VSCodium documents Windows signing by SignPath Foundation, but no signing certificate was verified for the Flatpak or current Windows build; macOS signing is credited to a contributor without an established certificate subject. The repository began 2018-08-13 and no single country of origin for the distributed community was established. NVD exact VSCodium CPE search found none. Recent NVD VSCodium text match CVE-2026-13323 affects the separate Open VSX Registry before 1.0.2, so no product-specific VSCodium CVE is counted. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review source-code and credential access, extension allowlists and update provenance, Open VSX publisher trust, integrated-terminal execution, SSH-agent exposure, secrets-service access, and development host connectivity. This Flatpak grants full host filesystem access, all devices, host SSH socket, network, and org.freedesktop.Flatpak D-Bus access; its README says host commands can run without an extra confirmation via flatpak-spawn --host or host-spawn. Assess runtime and upstream VS Code/Electron patch lag by exact version. The Open VSX registry vulnerability CVE-2026-13323 is an extension supply-chain concern, not a VSCodium executable CVE.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:05:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Open VSX Registry Stored XSS Enables Supply Chain Attack Against VS Code, Cursor, and Windsurf (CVE-2026-13323)](https://cert.ug/node/356) (2026-07-02 UTC): National CERT describes the Open VSX Registry before 1.0.2 and names VSCodium as a downstream extension consumer. This is registry and extension supply-chain exposure; it does not establish a vulnerable VSCodium executable.

## Sources

- [VSCodium Flathub package and icon](https://flathub.org/apps/com.vscodium.codium) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.vscodium.codium/blob/master/com.vscodium.codium.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.vscodium.codium/blob/master/com.vscodium.codium.yaml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/VSCodium/vscodium/blob/master/README.md) (First party)
- [Publisher or project history](https://api.github.com/repos/VSCodium/vscodium) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VSCodium) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
