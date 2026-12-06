---
title: Bitwarden Password Manager
slug: bitwarden-password-manager
category: password-managers
summary: Encrypted password-vault desktop client with account, organization, and credential workflows.
vendor: Bitwarden Inc.
website: https://bitwarden.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:17:38Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://bitwarden.com/help/desktop-app-feature-support/
  source_party: first-party
- name: macOS
  scope: Official desktop availability; the Mac App Store build observed below is version 2026.10.4.
  source: https://bitwarden.com/help/desktop-app-feature-support/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.bitwarden.desktop
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
chart_aliases:
- source_type: macos
  source_id: '1352778147'
  name: Bitwarden
  identity_source: https://apps.apple.com/us/app/bitwarden/id1352778147
  corroboration_source: https://community.bitwarden.com/t/bitwarden-2026-10-4-on-macos-14/103998
  scope_note: A user-submitted macOS crash report identifies this exact Mac App Store item ID,
    bundle com.bitwarden.desktop, process, and path for version 2026.10.4; verify the installed build.
platform_indicators:
  macOS:
    processes:
    - value: Bitwarden
      role: Mac App Store desktop client process in a version 2026.10.4 crash report
      source: https://community.bitwarden.com/t/bitwarden-2026-10-4-on-macos-14/103998
      source_party: third-party
    paths:
    - value: /Applications/Bitwarden.app/Contents/MacOS/Bitwarden
      role: Executable path of the same Mac App Store build, item ID 1352778147
      source: https://community.bitwarden.com/t/bitwarden-2026-10-4-on-macos-14/103998
      source_party: third-party
  Linux:
    processes:
    - value: bitwarden-app
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.bitwarden.desktop/blob/master/bitwarden.sh
      source_party: third-party
    - value: bw
      role: Optional Bitwarden CLI installed in x86-64 Flatpak
      source: https://github.com/flathub/com.bitwarden.desktop/blob/master/com.bitwarden.desktop.yaml
      source_party: third-party
      detect: false
    paths:
    - value: /app/Bitwarden/bitwarden-app
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.bitwarden.desktop/blob/master/bitwarden.sh
      source_party: third-party
    - value: /app/bin/bw
      role: Optional x86-64 Bitwarden CLI image
      source: https://github.com/flathub/com.bitwarden.desktop/blob/master/com.bitwarden.desktop.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/com.bitwarden.desktop/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: LastPass, Bitwarden users targeted with fake security alerts
  url: https://www.bleepingcomputer.com/news/security/lastpass-bitwarden-users-targeted-with-fake-security-alerts/
  published_utc: '2026-07-14'
  scope_note: Phishing targeted users of the brand; the article does not establish compromise
    of the Bitwarden desktop client.
---

# Bitwarden Password Manager

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:bitwarden:bitwarden:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bitwarden). NVD has the product family a:bitwarden:bitwarden; match affected versions to the installed Flathub build. This product family may be broader than the Linux desktop app; exclude server-only CVEs from desktop counts.

## Application brief

The desktop client unlocks encrypted vault data, manages credentials, supports organization collections and passkeys, and can integrate with browser extensions and biometrics. The reviewed Flathub script invokes /app/Bitwarden/bitwarden-app through zypak and also installs a separate bw CLI on x86-64. Local vault data and session state are high-value assets. [Official product](https://bitwarden.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.bitwarden.desktop) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://bitwarden.com/help/desktop-app-feature-support/) (first-party).
- **macOS:** Official desktop availability; the process and path below are observed in Mac App Store build 2026.10.4. [Source](https://bitwarden.com/help/desktop-app-feature-support/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.bitwarden.desktop) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.bitwarden.desktop/blob/master/com.bitwarden.desktop.yaml) declares `bitwarden.sh` as its launch command. The Linux process inventory includes `bitwarden-app`, with executable path `/app/Bitwarden/bitwarden-app`. The x86-64 manifest also installs the `bw` CLI at `/app/bin/bw`; it is a separate process from the desktop client. The generic two-letter CLI name is inventory context only and is excluded from generated hunts. The Flatpak per-app data and configuration root is `~/.var/app/com.bitwarden.desktop/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths. A [Bitwarden Community crash report](https://community.bitwarden.com/t/bitwarden-2026-10-4-on-macos-14/103998) (Third party, user submitted) identifies Mac App Store item `1352778147`, bundle `com.bitwarden.desktop`, and `Bitwarden` at `/Applications/Bitwarden.app/Contents/MacOS/Bitwarden` for version 2026.10.4. This supports a Mac process and path hunt for the exact chart identity, but a hit still needs package ID, installed version, and signature verification.

## Network telemetry

Client sync, authentication, and policy traffic goes to the configured Bitwarden cloud region or self-hosted base URL. A bitwarden-app network event is a lead; the server can be self-hosted, so a single vendor domain is not a complete presence indicator.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Bitwarden Inc.** [on the package listing](https://flathub.org/apps/com.bitwarden.desktop) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Bitwarden says it was founded in August 2016 and lists headquarters in Santa Barbara, California. Its blue shield icon on Flathub should be checked against package identity, not treated as signing evidence. [History source](https://bitwarden.com/tips/) (First Party). [Flathub package and icon](https://flathub.org/apps/com.bitwarden.desktop) (Third party).

## Analyst notes

The Flathub command bitwarden.sh is a shell wrapper; the reviewed native desktop image is /app/Bitwarden/bitwarden-app. The manifest separately includes the bw CLI. The mapped NVD bitwarden CPE count must not be conflated with Bitwarden Server CVEs. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review tenant ownership, SSO and MFA, vault sharing, collections, emergency access, device approval, encryption policy, offline cache, self-hosting, audit logs, and offboarding. Confirm approved installation source and enforce client update cadence.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T19:30:42Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

- [LastPass, Bitwarden users targeted with fake security alerts](https://www.bleepingcomputer.com/news/security/lastpass-bitwarden-users-targeted-with-fake-security-alerts/) (2026-07-14 UTC): Phishing targeted users of the brand; the article does not establish compromise of the Bitwarden desktop client.

## Sources

- [Bitwarden Password Manager Flathub package and icon](https://flathub.org/apps/com.bitwarden.desktop) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.bitwarden.desktop/blob/master/com.bitwarden.desktop.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.bitwarden.desktop/blob/master/bitwarden.sh) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://bitwarden.com/help/desktop-app-feature-support/) (First party)
- [Publisher or project history](https://bitwarden.com/tips/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bitwarden) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
