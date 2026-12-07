---
title: KeePassXC
slug: keepassxc
category: password-managers
summary: Local encrypted password-vault manager with browser, SSH-agent, and command-line integration.
vendor: KeePassXC Team
website: https://keepassxc.org/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:02:06Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://keepassxc.org/download/
  source_party: first-party
- name: macOS
  scope: Official desktop availability; macOS executable observations below include version 2.8.0.
  source: https://keepassxc.org/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.keepassxc.KeePassXC
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: KeePassXC
      role: Main macOS vault process in a version 2.8.0 crash report
      source: https://github.com/keepassxreboot/keepassxc/issues/13822
      source_party: third-party
    - value: keepassxc-proxy
      role: Optional browser-integration native messaging helper in project troubleshooting guidance
      source: https://github.com/keepassxreboot/keepassxc-browser/wiki/Troubleshooting-guide
      source_party: first-party
    - value: keepassxc-cli
      role: Optional macOS CLI binary; context only until a current package is verified
      source: https://github.com/keepassxreboot/keepassxc/issues/12129
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/KeePassXC.app/Contents/MacOS/KeePassXC
      role: Main macOS executable path in the version 2.8.0 crash report
      source: https://github.com/keepassxreboot/keepassxc/issues/13822
      source_party: third-party
    - value: /Applications/KeePassXC.app/Contents/MacOS/keepassxc-proxy
      role: Optional browser integration helper path in project troubleshooting guidance
      source: https://github.com/keepassxreboot/keepassxc-browser/wiki/Troubleshooting-guide
      source_party: first-party
    - value: /Applications/KeePassXC.app/Contents/MacOS/keepassxc-cli
      role: Optional CLI path in a maintainer-reviewed request; context only
      source: https://github.com/keepassxreboot/keepassxc/issues/12129
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: keepassxc
      role: Reviewed Flathub launch process
      source: https://raw.githubusercontent.com/keepassxreboot/keepassxc/1c2f23ef5914c0f442a00533def1689857afb5a7/src/CMakeLists.txt
      source_party: first-party
    - source_party: first-party
      value: keepassxc-cli
      detect: true
      source: https://raw.githubusercontent.com/keepassxreboot/keepassxc/1c2f23ef5914c0f442a00533def1689857afb5a7/src/cli/CMakeLists.txt
      role: Native CLI, dispatched by the Flatpak wrapper when the first argument is cli.
    - source_party: first-party
      value: keepassxc-proxy
      detect: true
      source: https://raw.githubusercontent.com/keepassxreboot/keepassxc/1c2f23ef5914c0f442a00533def1689857afb5a7/src/proxy/CMakeLists.txt
      role: Native browser integration proxy, dispatched by the Flatpak wrapper for supported
        browser arguments.
    paths:
    - value: /app/bin/keepassxc
      role: Reviewed Flathub launch executable image
      source: https://raw.githubusercontent.com/keepassxreboot/keepassxc/1c2f23ef5914c0f442a00533def1689857afb5a7/src/CMakeLists.txt
      source_party: first-party
    - source_party: first-party
      value: /app/bin/keepassxc-cli
      detect: true
      source: https://raw.githubusercontent.com/keepassxreboot/keepassxc/1c2f23ef5914c0f442a00533def1689857afb5a7/src/cli/CMakeLists.txt
      role: Native CLI executable in the reviewed Flatpak.
    - source_party: first-party
      value: /app/bin/keepassxc-proxy
      detect: true
      source: https://raw.githubusercontent.com/keepassxreboot/keepassxc/1c2f23ef5914c0f442a00533def1689857afb5a7/src/proxy/CMakeLists.txt
      role: Native browser integration proxy in the reviewed Flatpak.
    - source_party: third-party
      value: /app/bin/keepassxc-wrapper
      detect: false
      source: https://github.com/flathub/org.keepassxc.KeePassXC/blob/master/org.keepassxc.KeePassXC.yml
      role: Shell dispatch wrapper; context only, not the native image.
    - value: ~/.var/app/org.keepassxc.KeePassXC/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: KeePassXC 2.8.0 (Stable) released
  url: https://keepassxc.org/blog/2026-10-21-2.8.0-released/
  published_utc: '2026-10-21'
  scope_note: First-party release note identifies five security fixes; two have published NVD
    CVE records in this review window. Affected earlier versions; the reviewed Flatpak manifest
    packages 2.8.0.
---

# KeePassXC

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:keepassxc:keepassxc:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KeePassXC). NVD has the product family a:keepassxc:keepassxc; match affected versions to the installed Flathub build. Use a:keepassxc:keepassxc for the desktop product, excluding the separate keepassxc-browser extension family. NVD CPE mappings omit recent product-mentioned CVEs; use exact product and version scope.

## Application brief

KeePassXC opens and writes local KDBX vaults and supports credential generation, TOTP, passkeys, auto-type, SSH-agent integration, and an optional browser-extension bridge. It does not require a vendor cloud account for core vault use. The reviewed Flathub build is version 2.8.0: its /app/bin/keepassxc-wrapper dispatches to the native GUI image /app/bin/keepassxc, or to /app/bin/keepassxc-cli or /app/bin/keepassxc-proxy for CLI and browser requests. Vault use is a stronger presence signal than a favicon download or a visit to the website. [Official product](https://keepassxc.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.keepassxc.KeePassXC) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://keepassxc.org/download/) (first-party).
- **macOS:** Official desktop availability; the main process and path below are observed in version 2.8.0. [Source](https://keepassxc.org/download/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.keepassxc.KeePassXC) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.keepassxc.KeePassXC/blob/master/org.keepassxc.KeePassXC.yml) declares `keepassxc-wrapper` as its launch command. The Linux process inventory includes `keepassxc`, with executable path `/app/bin/keepassxc`. The Flatpak per-app data and configuration root is `~/.var/app/org.keepassxc.KeePassXC/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

A [user-submitted macOS 2.8.0 crash report](https://github.com/keepassxreboot/keepassxc/issues/13822) (Third party) identifies the `KeePassXC` main image at `/Applications/KeePassXC.app/Contents/MacOS/KeePassXC`. The project’s [browser troubleshooting guide](https://github.com/keepassxreboot/keepassxc-browser/wiki/Troubleshooting-guide) (First party) identifies an optional `keepassxc-proxy` image in the same bundle. A [maintainer-reviewed CLI request](https://github.com/keepassxreboot/keepassxc/issues/12129) lists `keepassxc-cli` there; it remains context only because the observed installed package and version were not established.

## Network telemetry

The reviewed Flatpak permits network access. Optional favicon retrieval and configured remote database synchronization can create outbound connections; the latter may use third-party storage or external tools. The native browser bridge uses a local per-user IPC endpoint rather than proving KeePassXC cloud traffic. Attribute any egress to the process and chosen integration before assigning a destination to the publisher.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **KeePassXC Team** [on the package listing](https://flathub.org/apps/org.keepassxc.KeePassXC) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

KeePassXC is published by the KeePassXC Team as a community open-source project. The public repository was created in February 2016. A legal company founding date and country of origin were not established from the reviewed sources. The official site and exact Flathub package carry the product iconography; icon reuse alone does not prove installation or signer identity. [History source](https://api.github.com/repos/keepassxreboot/keepassxc) (Third Party). [Flathub package and icon](https://flathub.org/apps/org.keepassxc.KeePassXC) (Third party).

## Analyst notes

The source repository creation date establishes the public project record, not incorporation or national origin. The reviewed 2.8.0 Flathub manifest disables the in-app update feature; patch assessment should use the installed Flatpak revision. Its shell wrapper is not the native GUI image. NVD CPE-only matching returned no six-month rows, but direct product-scoped NVD records identify two recent CVEs, both fixed by 2.8.0. No verified publisher code-signing certificate was established for this Linux Flatpak. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Record vault ownership, backup and recovery, master-key and hardware-token policy, permitted browser extensions, SSH-agent and auto-type exposure, clipboard clearing, vault sharing, and offboarding. Review who can read KDBX files, whether remote synchronization is enabled, and how vulnerable versions are updated. The Flatpak grants host filesystem, network, smart-card, USB-device, SSH-auth socket, and Secret Service access; validate which are needed in the environment.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T19:54:41Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-118673](https://nvd.nist.gov/vuln/detail/CVE-2026-118673) | 2026-10-29 | KeePassXC 2.3.0 before 2.8.0: browser integration can write beyond a fixed encryption buffer for a large authorized response; fixed in the reviewed 2.8.0 Flatpak. | 4.1 (v4.0, MEDIUM) |
| [CVE-2026-69150](https://nvd.nist.gov/vuln/detail/CVE-2026-69150) | 2026-10-13 | KeePassXC before 2.8.0-beta1: crafted legacy KDB import can cause a use-after-free and controlled write; fixed in the reviewed 2.8.0 Flatpak. | 4.3 (v4.0, MEDIUM) |

## Threat intelligence and security research

- [KeePassXC 2.8.0 (Stable) released](https://keepassxc.org/blog/2026-10-21-2.8.0-released/) (2026-10-21 UTC): First-party release note identifies five security fixes; two have published NVD CVE records in this review window. Affected earlier versions; the reviewed Flatpak manifest packages 2.8.0.

## Sources

- [KeePassXC Flathub package and icon](https://flathub.org/apps/org.keepassxc.KeePassXC) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.keepassxc.KeePassXC/blob/master/org.keepassxc.KeePassXC.yml) (Third party)
- [Product-specific executable mapping](https://raw.githubusercontent.com/keepassxreboot/keepassxc/1c2f23ef5914c0f442a00533def1689857afb5a7/src/CMakeLists.txt) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://keepassxc.org/download/) (First party)
- [Publisher or project history](https://api.github.com/repos/keepassxreboot/keepassxc) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KeePassXC) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
