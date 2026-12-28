---
title: DBeaver Community
slug: dbeaver-community
category: developer-tools
summary: Cross-platform SQL client and database administration IDE with JDBC drivers, query editing, data export,
  and connection management.
vendor: DBeaver Corporation
website: https://dbeaver.io/
updated: '2026-12-28'
updated_utc: '2026-12-28T16:15:53Z'
supported_os:
- name: Windows
  scope: DBeaver Community Windows desktop client, including the exact Microsoft Store CE package 9PNKDR50694P;
    direct EXE/ZIP installers use a separate root.
  source: https://dbeaver.io/download/
  source_party: first-party
- name: macOS
  scope: Community DBeaver.app desktop DMG, macOS 11 or later; separate from Enterprise app bundles.
  source: https://dbeaver.io/download/
  source_party: first-party
- name: Linux
  scope: Exact ranked Flathub io.dbeaver.DBeaverCommunity Flatpak; vendor also offers DEB, RPM, tarball, and
    Snap with different paths.
  source: https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/io.dbeaver.DBeaverCommunity.yml
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: dbeaver.exe
    role: Main Windows Community image; require Store package or direct-installer path guard to distinguish
      other channels
    source: https://github.com/orgs/dbeaver/discussions/37282
    source_party: third-party
  - value: dbeaverc.exe
    role: Console-enabled Community executable; require direct-installer path guard
    source: https://github.com/dbeaver/dbeaver/wiki/Command-Line
    source_party: first-party
  paths:
  - value: C:\Program Files\DBeaver\
    role: Observed direct-installer root; context only, not a Microsoft Store package detector
    source: https://github.com/dbeaver/dbeaver/issues/42212
    source_party: third-party
    detect: false
  - value: C:\Program Files\WindowsApps\DBeaverCorp.DBeaverCE_*__1b7tdvn0p0f9y
    role: Default version- and architecture-tolerant Microsoft Store CE package root derived from exact catalog
      family and MSIX package-volume rules
    source: https://displaycatalog.mp.microsoft.com/v7.0/products/9PNKDR50694P?market=US&languages=en-US
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: dbeaver
      role: Community Mac executable inside DBeaver.app
      source: https://github.com/dbeaver/dbeaver/wiki/Command-Line
      source_party: first-party
    paths:
    - value: /Applications/DBeaver.app/Contents/MacOS/dbeaver
      role: Publisher-documented Community Mac executable path
      source: https://github.com/dbeaver/dbeaver/wiki/Command-Line
      source_party: first-party
  Linux:
    processes:
    - value: dbeaver
      role: Main Flatpak image executed by the package wrapper
      source: https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/run.sh
      source_party: third-party
    - value: dbeaver-wrapper
      role: Flatpak launcher script; it execs dbeaver and may appear only briefly
      detect: false
      source: https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/run.sh
      source_party: third-party
    paths:
    - value: /app/bin/dbeaver
      role: Exact Flatpak internal DBeaver image installed and launched by the Flathub manifest
      source: https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/io.dbeaver.DBeaverCommunity.yml
      source_party: third-party
    - value: /app/bin/dbeaver-wrapper
      role: Flatpak wrapper entry point; context only after exec replacement
      detect: false
      source: https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/io.dbeaver.DBeaverCommunity.yml
      source_party: third-party
recent_research:
- title: XXE Vulnerability in DBeaver XMLPanelEditor
  url: https://github.com/dbeaver/dbeaver/security/advisories/GHSA-fjgx-27v4-9fhf
  published_utc: '2026-12-02'
  scope_note: Vendor security advisory for DBeaver versions through 26.0.5, fixed in 26.1.0; exact ranked Flatpak
    manifest currently pins 26.2.5, so this is historical exposure context.
chart_aliases:
- source_type: windows
  source_id: 9PNKDR50694P
  name: DBeaver CE
  identity_source: https://www.microsoft.com/en-us/p/dbeaver-ce/9pnkdr50694p
  corroboration_source: https://dbeaver.io/download/
  scope_note: Exact Windows Store DBeaver CE desktop package, family DBeaverCorp.DBeaverCE_1b7tdvn0p0f9y; the
    existing direct installer and ranked Linux Flatpak use other image paths.
---

# DBeaver Community

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DBeaver%20Community%20Flatpak). Older version-specific DBeaver CPEs exist, but a current exact Flathub Community package CPE was not verified.

## Application brief

[DBeaver Community](https://dbeaver.io/) is a desktop database client and SQL IDE. It manages connection profiles, uses drivers to communicate with relational and other data sources, lets users query and edit data, and exports results. The ranked Linux identity is [Flathub `io.dbeaver.DBeaverCommunity`](https://flathub.org/apps/io.dbeaver.DBeaverCommunity). Its [manifest](https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/io.dbeaver.DBeaverCommunity.yml) imports the upstream Community tarball and declares the Flatpak command `dbeaver-wrapper`, with `/app/bin/dbeaver` as the main application. Community, Enterprise, Team, and CloudBeaver are distinct editions; the Microsoft Store CE listing is another Community distribution with a different Windows image path.

## Operating system support

The [publisher's download page](https://dbeaver.io/download/) lists Windows 10+, macOS 11+, and Linux builds. This brief includes platform-specific footprints below. The reviewed chart links cover the exact Linux Flatpak and Windows Store CE package separately; neither implies installation of the other channel or of the macOS DMG.

## Endpoint footprint

The [Flathub manifest](https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/io.dbeaver.DBeaverCommunity.yml) installs the upstream app as `/app/bin/dbeaver`, places the launcher at `/app/bin/dbeaver-wrapper`, and keeps the package ID `io.dbeaver.DBeaverCommunity`. The [wrapper](https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/run.sh) ends with `exec /app/bin/dbeaver`, so the wrapper may disappear quickly while `dbeaver` remains. Correlate a Linux process with Flatpak application ID or deployment metadata; `/app/bin/dbeaver` is an internal sandbox path, not a host-global executable.

The [publisher's Mac command-line guide](https://github.com/dbeaver/dbeaver/wiki/Command-Line) specifies `/Applications/DBeaver.app/Contents/MacOS/dbeaver`. On Windows, a [Community-install discussion](https://github.com/orgs/dbeaver/discussions/37282) uses `C:\Program Files\DBeaver\dbeaver.exe`, and [publisher documentation](https://github.com/dbeaver/dbeaver/wiki/Command-Line) identifies `dbeaverc.exe` as the console variant. A [2026 issue](https://github.com/dbeaver/dbeaver/issues/42212) corroborates the `C:\Program Files\DBeaver` direct-installer directory; user-local and Store installs differ. Generated Windows searches pair the image names with that directory. The Linux chart ID must be evaluated from its Flatpak evidence, not a Windows direct-installer path.

The [publisher’s Windows download page](https://dbeaver.io/download/) links directly to the [DBeaver CE Store product](https://www.microsoft.com/en-us/p/dbeaver-ce/9pnkdr50694p). Its [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PNKDR50694P?market=US&languages=en-US) identifies package family `DBeaverCorp.DBeaverCE_1b7tdvn0p0f9y` and desktop package application ID `DBeaver`; the publisher’s [command-line guide](https://github.com/dbeaver/dbeaver/wiki/Command-Line) documents `dbeaver.exe` for Windows. Under the [default MSIX package-volume rule](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes), a Store image is staged under `C:\Program Files\WindowsApps\<package_full_name>`. The added Store path selector pairs that exact package family with the executable name. This is a package-root derivation, not an observed full executable path for every Store version; confirm the installed package and `FolderPath`. Alternate package volumes need separate review. The existing `C:\Program Files\DBeaver` selector describes a direct installer and does not by itself establish the Store edition.

## Network telemetry

DBeaver makes outbound database connections according to each profile, driver, and configured host. The [Flatpak manifest](https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/io.dbeaver.DBeaverCommunity.yml) grants network sharing, SSH agent, secret-service access, and home-directory access; driver downloads and updates can add destinations. There is no single publisher domain whose DNS event proves installation. Correlate process, Flatpak ID, database destination, query or export activity, and user authorization. The [Flatpak wrapper](https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/run.sh) also manages local Eclipse and DBeaver workspace migration and host CA trust material, which can alter the user's data and TLS environment.

## Signing certificates

The [Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PNKDR50694P?market=US&languages=en-US) lists package publisher certificate name `CN=F74B5FC8-3957-4A05-812E-9F2BFEBAEC05` and display publisher DBeaver Corp. This opaque package subject is not a verified leaf image certificate or fingerprint for `dbeaver.exe`; the existing review of other channels does not automatically apply to this Store build.


The exact Linux chart product is a Flathub Flatpak assembled from an upstream release. The [manifest](https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/io.dbeaver.DBeaverCommunity.yml) pins upstream archives by SHA-256, but this is source provenance, not a publisher-signed leaf certificate for the running binary. The reviewed sources did not establish current Windows Authenticode, macOS Developer ID, or Flatpak repository signing identities. Verify each deployed channel separately.

## Company and iconography

[DBeaver's history](https://dbeaver.com/company/) says Serge Rider started the application in **2010** and the commercial company opened in **2017**. The [company contact page](https://dbeaver.com/company/contact/) lists Wilmington, Delaware, **United States**; a third-party [company profile](https://www.gartner.com/reviews/product/dbeaver?marketSeoName=analytics-query-accelerators) independently lists 2017 and Wilmington. This is company origin evidence, distinct from the project's 2010 start. The [Community icon sources](https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/io.dbeaver.DBeaverCommunity.yml) are installed into the Flatpak as `io.dbeaver.DBeaverCommunity` hicolor assets; the beaver logo is visual context, not endpoint proof.

## Analyst notes

A guarded process identifies the desktop client; it does not establish which database was opened or whether records were exported. Review connection profile, driver, database account, query history, files written, and user intent. Store database credentials and SSH keys under approved policy. The [December 2026 XXE advisory](https://github.com/dbeaver/dbeaver/security/advisories/GHSA-fjgx-27v4-9fhf) affects versions through 26.0.5 with user interaction and a specific XML editor setting; the reviewed Flatpak manifest pins 26.2.5. Confirm actual installed version rather than treating every DBeaver instance as vulnerable.

## TPRM intake considerations

**Potential risk.** DBeaver can reach sensitive databases, execute SQL, export data, use SSH tunnels, and store credentials and drivers. The Flatpak permissions include network, home directory, and host secret service access. Community plugins and downloaded JDBC drivers add supply-chain and data-access surfaces. The product-specific XXE issue shows that malicious database content can matter even when the database connection itself is authorized.

**Questions and evidence to request.** Confirm permitted data sources and database roles, connection encryption and trust-store policy, credential storage, driver provenance, plugin allowlisting, SQL and export auditability, SSH tunnel controls, workspace migration behavior, update channel, package verification, vulnerability handling, incident contact, and offboarding of profiles and cached data. Record the exact Flatpak commit or Store package full name, distribution channel, and DBeaver version for vulnerability assessment.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-22 through 2026-12-22 UTC and mention this product explicitly; checked 2026-12-22T22:30:57Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-59824](https://nvd.nist.gov/vuln/detail/CVE-2026-59824) | 2026-12-08 | DBeaver XMLPanelEditor in versions through 26.0.5 can resolve external entities from crafted database XML after user interaction with the compact-value setting, possibly reading local files or making unintended requests. | 3.1 (v3.1, LOW) |

## Threat intelligence and security research

- [XXE Vulnerability in DBeaver XMLPanelEditor](https://github.com/dbeaver/dbeaver/security/advisories/GHSA-fjgx-27v4-9fhf) (Publisher advisory, 2026-12-02; local-file disclosure or unintended requests possible when affected versions process crafted XML database content with the specified setting.)

## Sources

- [DBeaver Community downloads and OS support](https://dbeaver.io/download/) (First party)
- [Flathub package manifest](https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/io.dbeaver.DBeaverCommunity.yml) (Third party; exact Flatpak ID, commands, package content, permissions)
- [Flathub launch wrapper](https://raw.githubusercontent.com/flathub/io.dbeaver.DBeaverCommunity/master/run.sh) (Third party; actual Linux exec and workspace behavior)
- [DBeaver command-line guide](https://github.com/dbeaver/dbeaver/wiki/Command-Line) (First party; Mac and Windows executables)
- [Windows Community directory example](https://github.com/dbeaver/dbeaver/issues/42212) (Third party; direct-installer path)
- [DBeaver company history](https://dbeaver.com/company/) (First party; project and company dates)
- [DBeaver corporate contact](https://dbeaver.com/company/contact/) (First party; US address)
- [DBeaver XML editor advisory](https://github.com/dbeaver/dbeaver/security/advisories/GHSA-fjgx-27v4-9fhf) (First party; CVE, score, scope, fix)
- [NVD historical CPE example](https://nvd.nist.gov/products/cpe/detail/50ab5bdb-ef53-4673-b3cc-de9fa722598c) (Third party; older version-specific identity)

- [Publisher download page linking exact Store product](https://dbeaver.io/download/) (First party; Community Windows Store availability and product identity; reviewed 2026-12-28T16:15:53Z)
- [Exact DBeaver CE Store listing](https://www.microsoft.com/en-us/p/dbeaver-ce/9pnkdr50694p) (Store platform; ranked identity and icon; reviewed 2026-12-28T16:15:53Z)
- [Microsoft catalog for Store ID 9PNKDR50694P](https://displaycatalog.mp.microsoft.com/v7.0/products/9PNKDR50694P?market=US&languages=en-US) (Store platform; package family, package publisher, desktop target; reviewed 2026-12-28T16:15:53Z)
- [Microsoft MSIX package-volume rules](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) (First-party platform documentation; default Store image root and alternate-volume caveat; reviewed 2026-12-28T16:15:53Z)
