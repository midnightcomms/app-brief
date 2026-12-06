---
title: CurseForge
slug: curseforge
category: gaming
summary: Desktop mod and modpack manager for supported games, including Minecraft and World of
  Warcraft.
vendor: Overwolf Ltd.
website: https://download.curseforge.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:59Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://download.curseforge.com/
  source_party: first-party
- name: macOS
  scope: Official macOS desktop build; the recorded process and path are historical context only.
  source: https://download.curseforge.com/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.overwolf.curseforge
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: curseforge
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.overwolf.curseforge/blob/master/curseforge.sh
      source_party: third-party
    paths:
    - value: /app/curseforge/curseforge
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.overwolf.curseforge/blob/master/curseforge.sh
      source_party: third-party
    - source_party: third-party
      value: /app/bin/curseforge
      detect: false
      source: https://github.com/flathub/com.overwolf.curseforge/blob/master/com.overwolf.curseforge.yml
      role: Flatpak shell wrapper; it dispatches through zypak-wrapper to the bundled Electron
        image.
    - value: ~/.var/app/com.overwolf.curseforge/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: "CurseForge"
      role: "macOS process in a 2022 crash report for bundle ID com.overwolf.curseforge; historical image evidence, context only"
      source: https://forums.minecraftforge.net/topic/108082-immediate-crash-upon-opening-curseforge-launcher-on-most-recent-macos/
      source_party: third-party
      detect: false
    paths:
    - value: "/Applications/CurseForge.app/Contents/MacOS/CurseForge"
      role: "Exact executable path in a 2022 macOS crash report; verify on current installed builds, context only"
      source: https://forums.minecraftforge.net/topic/108082-immediate-crash-upon-opening-curseforge-launcher-on-most-recent-macos/
      source_party: third-party
      detect: false
recent_research:
- title: We found malware in 34 Minecraft projects that were still online
  url: https://modgrade.com/articles/modrinth-curseforge-malware-october-2026
  published_utc: '2026-10-27'
  scope_note: Modgrade found 25 malicious Minecraft projects hosted on CurseForge and nine on
    Modrinth from 20–24 October 2026; all were removed. This is third-party hosted-content risk,
    not evidence of a compromised CurseForge desktop binary.
---

# CurseForge

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CurseForge+desktop+app). No exact current NVD CPE was returned for the reviewed CurseForge product search; similar names and dependencies are excluded. NVD CPE keyword CurseForge returned only the Jenkins CurseForge Publisher plugin. That is not the Overwolf desktop app and must be excluded.

## Application brief

CurseForge searches, downloads, installs, updates, imports, and exports game mods and modpacks; it also creates and launches game profiles. The exact com.overwolf.curseforge Flathub package contains a vendor-supplied Linux Electron bundle pinned by SHA-512. Its /app/bin/curseforge shell entry runs zypak-wrapper, which executes the bundled native image /app/curseforge/curseforge. A downloaded game or mod is separate code and should not be labeled a CurseForge executable. The app includes advertising and an optional paid subscription. [Official product](https://download.curseforge.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.overwolf.curseforge) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://download.curseforge.com/) (first-party).
- **macOS:** Official macOS desktop build; the recorded process and path are historical context only. [Source](https://download.curseforge.com/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.overwolf.curseforge) (third-party).

## Endpoint footprint

**macOS inventory:** CurseForge [currently supports macOS 12 and later](https://support.curseforge.com/support/solutions/articles/9000193488-getting-started/1000) (first party). A 2022 user-submitted crash report identifies `CurseForge` at `/Applications/CurseForge.app/Contents/MacOS/CurseForge` with bundle ID `com.overwolf.curseforge` ([report](https://forums.minecraftforge.net/topic/108082-immediate-crash-upon-opening-curseforge-launcher-on-most-recent-macos/), third party). This is historical image evidence and is context only until a current installed Mac build is checked. Vendor [uninstall guidance](https://support.curseforge.com/support/solutions/articles/9000240272-uninstalling-the-curseforge-app) also identifies macOS application-support and log folders as data, not executable paths.

The reviewed [Flatpak manifest](https://github.com/flathub/com.overwolf.curseforge/blob/master/com.overwolf.curseforge.yml) declares `curseforge` as its launch command. The Linux process inventory includes `curseforge`, with executable path `/app/curseforge/curseforge`. The Flatpak per-app data and configuration root is `~/.var/app/com.overwolf.curseforge/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Linux Flatpak grants network access. Expect application API and CDN requests for catalog browsing, mod files, pack metadata, version checks, account or SSO flows, and advertising; game launchers and downloaded mods may make their own connections. Destinations can vary by game and content source. Join the /app/curseforge/curseforge image or exact Flatpak ID with download and connection events; a CurseForge domain lookup alone establishes a visit, not installation. The reviewed manifest permits a Documents/curseforge directory and a status-notifier D-Bus interface.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Overwolf** [on the package listing](https://flathub.org/apps/com.overwolf.curseforge) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Overwolf Ltd. is the Israeli gaming-app ecosystem company behind CurseForge. Overwolf dates itself to 2010 and describes CurseForge as its mod hub. Its official download page uses the CurseForge flame/forge mark and separately offers Windows, macOS, and Linux builds. The charted Flathub ID and icon are tied to the Linux package; an icon or web visit alone does not prove the executable or signer. [History source](https://www.overwolf.com/our-story/) (First Party). [Flathub package and icon](https://flathub.org/apps/com.overwolf.curseforge) (Third party).

## Analyst notes

Overwolf says it started in 2010; that is the publisher founding year, not the CurseForge product launch year. Its own ISO 27001 registration gives an Israeli company address, but that certificate is an organizational security certification, not an application code-signing certificate. Exact Flathub version in the reviewed manifest is 1.328.0-43478 on x86_64. Windows and macOS builds have different image names and paths; the Linux indicators here must not be applied to them. No verified Linux package code-signing certificate was established. NVD CurseForge keyword results identify a Jenkins CurseForge Publisher plugin, a different product; no product-specific CPE or six-month NVD CVE was found for this app. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Assess whether game modding is authorized, which employees can sign in via third-party SSO, what profile and account data the app stores, and whether advertising or analytics is acceptable. Treat each mod and imported pack as a software supply-chain input: record provenance, malware scanning, executable scripts, update behavior, and removal workflow. A 2026 investigation found malicious Minecraft projects hosted on CurseForge; it did not establish compromise of the desktop app. Review the specific Linux Flatpak release, vendor update path, and documented permissions before approving use.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:12:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [We found malware in 34 Minecraft projects that were still online](https://modgrade.com/articles/modrinth-curseforge-malware-october-2026) (2026-10-27 UTC): Modgrade found 25 malicious Minecraft projects hosted on CurseForge and nine on Modrinth from 20–24 October 2026; all were removed. This is third-party hosted-content risk, not evidence of a compromised CurseForge desktop binary.

## Sources

- [CurseForge macOS support and minimum version](https://support.curseforge.com/support/solutions/articles/9000193488-getting-started/1000) (First party)
- [CurseForge Flathub package and icon](https://flathub.org/apps/com.overwolf.curseforge) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.overwolf.curseforge/blob/master/com.overwolf.curseforge.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.overwolf.curseforge/blob/master/curseforge.sh) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://download.curseforge.com/) (First party)
- [Publisher or project history](https://www.overwolf.com/our-story/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CurseForge+desktop+app) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
