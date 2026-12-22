---
title: Free Download Manager
slug: free-download-manager
category: utilities
summary: Cross-platform download manager with segmented HTTP downloads, BitTorrent, magnet links, and browser integration.
vendor: Softdeluxe
website: https://www.freedownloadmanager.org/
updated: '2026-12-22'
updated_utc: '2026-12-22T22:31:03Z'
supported_os:
- name: Windows
  scope: Vendor Windows 10/11 desktop installer and Store option; reviewed process and installation paths describe desktop installer versions, not every Store package.
  source: https://www.freedownloadmanager.org/download.htm
  source_party: first-party
- name: macOS
  scope: Vendor Intel and Apple Silicon DMG builds; Homebrew cask and independent installer analysis corroborate the app bundle.
  source: https://www.freedownloadmanager.org/download.htm
  source_party: first-party
- name: Linux
  scope: Reviewed stable Flathub Flatpak org.freedownloadmanager.Manager; vendor DEB is a separate packaging channel.
  source: https://flathub.org/apps/org.freedownloadmanager.Manager
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: fdm.exe
    role: Main Windows desktop process observed in Softdeluxe application inventory
    source: https://vulndetect.org/topic/863/solved-free-download-manager-no-longer-detected-new-vendor/
    source_party: third-party
  - value: helperservice.exe
    role: Historical 6.20 Windows helper; version-dependent context only
    source: https://www.windowstasks.com/company/softdeluxe
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Softdeluxe\Free Download Manager\
    role: Observed all-users Windows desktop installer root; per-user and Store installations can differ
    source: https://www.advanceduninstaller.com/Free-Download-Manager-All-users--ecbe2524c122bc073a7552440273009e-application.htm
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: fdm
      role: Main macOS app executable observed in a product-specific launch-agent command
      source: https://discussions.apple.com/thread/256352193
      source_party: third-party
    paths:
    - value: /Applications/Free Download Manager.app/
      role: Homebrew cask target and observed macOS desktop app bundle
      source: https://formulae.brew.sh/cask/free-download-manager
      source_party: third-party
    - value: /Applications/Free Download Manager.app/Contents/MacOS/wenativehost
      role: Browser native-messaging helper observed in Brave integration report; corroboration only
      source: https://github.com/brave/brave-browser/issues/12202
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: fdm
      role: Flatpak launch command and vendor application executable
      source: https://github.com/flathub/org.freedownloadmanager.Manager/blob/master/org.freedownloadmanager.Manager.yml
      source_party: third-party
      command_line_marker: /app/extra/opt/freedownloadmanager/fdm
    paths:
    - value: /app/extra/opt/freedownloadmanager/fdm
      role: Vendor DEB binary unpacked into the Flathub Flatpak extra directory
      source: https://github.com/flathub/org.freedownloadmanager.Manager/blob/master/org.freedownloadmanager.Manager.yml
      source_party: third-party
    - value: /app/bin/fdm
      role: Flatpak shell wrapper that launches the vendor binary; transient launch evidence
      source: https://github.com/flathub/org.freedownloadmanager.Manager/blob/master/org.freedownloadmanager.Manager.yml
      source_party: third-party
    - value: ~/.var/app/org.freedownloadmanager.Manager/
      role: Per-app Flatpak data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Free Download Manager for Windows through 6.26.2.6190 Mark-of-the-Web Bypass
  url: https://www.vulncheck.com/advisories/free-download-manager-for-windows-through-6.26.2.6190-mark-of-the-web-bypass
  published_utc: '2026-12-03'
  scope_note: CVE-2026-142777 concerns Windows versions through 6.26.2.6190; Linux Flatpak and macOS editions are not named, and newer versions require independent assessment.
---

# Free Download Manager

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=free+download+manager). The exact freedownloadmanager:free_download_manager CPE family found on 2026-12-10 lists only legacy 2.x and 3.x versions; it does not establish a match for current 6.x Windows, macOS, or Flathub Linux builds.

## Application brief

Free Download Manager (FDM) accelerates and organizes downloads using segmented transfers and resume support. It also handles BitTorrent and magnet links, browser interception through extensions and a native-messaging helper, download scheduling, and add-ons. The [publisher's platform page](https://www.freedownloadmanager.org/download.htm) offers Windows, macOS, Linux, and Android builds. The reviewed chart identity is the Linux [Flathub `org.freedownloadmanager.Manager` package](https://flathub.org/apps/org.freedownloadmanager.Manager), which repackages a vendor DEB and is maintained as a separate Flatpak manifest. Its current upstream application code is proprietary; the Flathub package itself is a wrapper around vendor binaries.

## Operating system support

The vendor offers Windows 10/11 installers and a Microsoft Store option, macOS Intel and Apple Silicon DMGs, and a Linux DEB as well as the linked Flathub build. Windows, macOS, and Linux endpoint evidence below is scoped to those respective channels. The vendor also offers Android, which is outside this desktop chart. A Store package, legacy 3.x release, or distro-specific Linux build can have different paths, versions, and update behavior.

## Endpoint footprint

**Windows.** An independent [FDM version inventory](https://vulndetect.org/topic/863/solved-free-download-manager-no-longer-detected-new-vendor/) shows `fdm.exe` under `C:\Program Files\Softdeluxe\Free Download Manager\` for version 6.10. A newer [all-users 6.30.1 installer inventory](https://www.advanceduninstaller.com/Free-Download-Manager-All-users--ecbe2524c122bc073a7552440273009e-application.htm) confirms the same root and executable. A [current-user 6.33 inventory](https://www.advanceduninstaller.com/Free-Download-Manager-Current-user--a1cf74a2b9b831405db36740fdf18d93-application.htm) instead places it under the user's `AppData\Local\Programs\Softdeluxe\Free Download Manager\`; the generated guarded Windows process search covers the all-users root and can miss this per-user form. `helperservice.exe` appears in a [6.20 file inventory](https://www.windowstasks.com/company/softdeluxe) but is version-dependent and excluded from generic detections.

**macOS.** The [Homebrew cask](https://formulae.brew.sh/cask/free-download-manager) identifies `/Applications/Free Download Manager.app/` as the installed bundle. A third-party [Mac endpoint diagnostic](https://discussions.apple.com/thread/256352193) records an `org.freedownloadmanager.fdm5.helper` launch agent invoking the `fdm` executable inside that bundle. A [browser integration report](https://github.com/brave/brave-browser/issues/12202) names the bundled `wenativehost` helper; its presence is contextual and does not prove active download interception.

**Linux.** The [Flathub manifest](https://github.com/flathub/org.freedownloadmanager.Manager/blob/master/org.freedownloadmanager.Manager.yml) sets Flatpak ID `org.freedownloadmanager.Manager` and command `fdm`, installs a wrapper at `/app/bin/fdm`, and has that wrapper launch `/app/extra/opt/freedownloadmanager/fdm` from the vendor DEB payload. The wrapper can be transient; verify the Flatpak ref and actual binary command line. Standard per-app data sits under `~/.var/app/org.freedownloadmanager.Manager/`.

## Network telemetry

FDM deliberately connects to user-selected download URLs, torrent peers, trackers, magnet metadata sources, and optional update or add-on services. Its [features page](https://www.freedownloadmanager.org/features.htm) documents BitTorrent, accelerated transfer, and browser integration. The [Flathub manifest](https://github.com/flathub/org.freedownloadmanager.Manager/blob/master/org.freedownloadmanager.Manager.yml) grants network and Downloads-folder access; browser integration is [reported as limited](https://github.com/flathub/org.freedownloadmanager.Manager/blob/master/README.md) in that Flatpak channel. The `files2.freedownloadmanager.org` host is a vendor download distribution endpoint, not an exclusive run-time beacon. Hunt with the identified process and package paths plus connection destination, downloaded file origin, torrent activity, user, and timing. Arbitrary remote hosts are expected for this product, so network destinations alone cannot prove FDM installation or trustworthiness.

## Signing certificates

An independent [December 2026 analysis](https://macsoftpark.net/free-download-manager/) of vendor macOS 6.36.0 DMGs reports signer **Developer ID: Tatyana Livinskaya (team 8CK79SY7LA)** and Apple notarization for both chip builds; this does not establish a certificate fingerprint or signer for every Mac version. Windows application metadata attributes `fdm.exe` to **Softdeluxe**, but no current, product-specific Windows Authenticode leaf or chain was verified. A signer name must be checked on the installed binary, and the macOS signer should not be applied to Windows or Linux.

## Company and iconography

FreeDownloadManager.ORG is the product brand; Windows binary metadata and [independent publisher discussion](https://vulndetect.org/topic/863/solved-free-download-manager-no-longer-detected-new-vendor/) identify Softdeluxe as the associated company. The [vendor site](https://www.freedownloadmanager.org/) says the project has more than 20 years of development; third-party [contemporary release records](https://www.tacktech.org/category.cfm?cat=Internet+Applications&perpage=20&start=3041&subtype=Tech) document FDM 1.0 in 2004. A precise incorporation date and current corporate jurisdiction were not independently established. Historical Softdeluxe signing subjects and the present Mac individual signer differ, so they should not be collapsed into one corporate identity. The vendor's website and [Flathub listing](https://flathub.org/apps/org.freedownloadmanager.Manager) provide the current circular FDM icon and screenshots.

## Analyst notes

The December 2026 [VulnCheck advisory](https://www.vulncheck.com/advisories/free-download-manager-for-windows-through-6.26.2.6190-mark-of-the-web-bypass) and [NVD CVE record](https://nvd.nist.gov/vuln/detail/CVE-2026-142777) specifically concern **Windows versions through 6.26.2.6190** that omit Mark-of-the-Web on downloaded files. NVD had not mapped this CVE to a current product CPE at review time; the older NVD CPE records describe legacy 2.x and 3.x versions. Do not project the Windows finding onto the reviewed Linux Flatpak or Mac build. A separate 2023 [Kaspersky investigation](https://www.kaspersky.com/about/press-releases/kaspersky-reveals-three-year-long-suspected-supply-chain-attack-targeting-linuxx) documented malicious Linux download redirects during 2020–2022; it is historical supply-chain context, not a claim that today's Flathub ref is compromised. Verify distribution source and revision. Similarly named WordPress Download Manager CVEs belong to another product.

## TPRM intake considerations

**Potential risk.** FDM can fetch arbitrary files, handle torrents, interact with browser downloads and native messaging, and write into the user's Downloads folder. Those capabilities affect malware ingress, copyright and acceptable-use exposure, privacy, and network egress. Historical Linux distribution compromise and varying platform signers raise a provenance question; the Windows Mark-of-the-Web finding raises a version-specific security-control question.

**Questions and evidence to request.** Record the business owner and approved use, torrent policy, allowed download destinations, browser-extension permissions and native messaging, update and add-on channels, artifact scanning, version inventory by OS, Windows Mark-of-the-Web behavior, package hashes and signer validation, Flatpak remote/revision, incident-response contact, retention and privacy terms, and offboarding. Treat vendor download host, Homebrew cask, and Flathub ref as distinct supply-chain paths.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-22 through 2026-12-22 UTC and mention this product explicitly; checked 2026-12-22T22:30:57Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-144215](https://nvd.nist.gov/vuln/detail/CVE-2026-144215) | 2026-12-03 | Free Download Manager for macOS before 6.27.0.6265 omits the quarantine attribute on downloaded files, allowing malicious applications, installers or scripts to bypass Gatekeeper first-launch checks. | 4.8 (v4.0, MEDIUM) |
| [CVE-2026-142777](https://nvd.nist.gov/vuln/detail/CVE-2026-142777) | 2026-12-03 | Windows Free Download Manager through 6.26.2.6190 omits Mark-of-the-Web on downloads, allowing downloaded scripts and documents to bypass associated Windows warnings; Linux and macOS editions are not named. | 4.8 (v4.0, MEDIUM) |

## Threat intelligence and security research

- [Free Download Manager for Windows through 6.26.2.6190 Mark-of-the-Web Bypass](https://www.vulncheck.com/advisories/free-download-manager-for-windows-through-6.26.2.6190-mark-of-the-web-bypass) (2026-12-03 UTC): The CNA describes CVE-2026-142777, CVSS 4.0 score 4.8, for older Windows builds. It does not state that the Flathub Linux package or macOS build is affected.

## Sources

- [Vendor product, icon, platform, and features](https://www.freedownloadmanager.org/) (First party)
- [Vendor Windows, macOS, Linux, and Android builds](https://www.freedownloadmanager.org/download.htm) (First party)
- [Vendor feature and protocol overview](https://www.freedownloadmanager.org/features.htm) (First party)
- [Exact Linux Flathub product](https://flathub.org/apps/org.freedownloadmanager.Manager) (Third party)
- [Flathub manifest, fdm command, wrapper, payload, permissions](https://github.com/flathub/org.freedownloadmanager.Manager/blob/master/org.freedownloadmanager.Manager.yml) (Third party)
- [Flathub browser integration limitation](https://github.com/flathub/org.freedownloadmanager.Manager/blob/master/README.md) (Third party)
- [Windows 6.10 executable and publisher inventory](https://vulndetect.org/topic/863/solved-free-download-manager-no-longer-detected-new-vendor/) (Third party)
- [Windows all-users 6.30.1 installation inventory](https://www.advanceduninstaller.com/Free-Download-Manager-All-users--ecbe2524c122bc073a7552440273009e-application.htm) (Third party)
- [Windows current-user 6.33 installation inventory](https://www.advanceduninstaller.com/Free-Download-Manager-Current-user--a1cf74a2b9b831405db36740fdf18d93-application.htm) (Third party)
- [macOS Homebrew cask bundle](https://formulae.brew.sh/cask/free-download-manager) (Third party)
- [macOS fdm launch-agent observation](https://discussions.apple.com/thread/256352193) (Third party)
- [macOS browser helper observation](https://github.com/brave/brave-browser/issues/12202) (Third party)
- [macOS 6.36.0 DMG signer observation](https://macsoftpark.net/free-download-manager/) (Third party)
- [CNA Windows Mark-of-the-Web advisory](https://www.vulncheck.com/advisories/free-download-manager-for-windows-through-6.26.2.6190-mark-of-the-web-bypass) (Third party)
- [NVD CVE record](https://nvd.nist.gov/vuln/detail/CVE-2026-142777) (Third party)
- [Historical Linux distribution compromise](https://www.kaspersky.com/about/press-releases/kaspersky-reveals-three-year-long-suspected-supply-chain-attack-targeting-linuxx) (Third party)
- [NVD CPE search, historical entries only](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=free+download+manager) (Third party)
