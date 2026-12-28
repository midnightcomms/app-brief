---
title: Dropbox
slug: dropbox
category: cloud-storage
summary: File sync and sharing platform with desktop integration and mobile access.
vendor: Dropbox, Inc.
website: https://www.dropbox.com/
chart_aliases:
- source_type: windows
  source_id: 9NK4T08DHQ80
  name: Dropbox
  identity_source: https://www.microsoft.com/de-at/p/dropbox/9nk4t08dhq80
  corroboration_source: https://community.dropbox.com/en/discussion/861748/dropbox-desktop-client-failing-with-permissionerror-winerror-2147024891-access-is-denied
  scope_note: Microsoft's live Windows.Desktop catalog maps this Store ID to DropboxInc.Dropbox_xbfy0k16fey96; user-supplied Store-client crash traces observe Dropbox.exe inside that exact package family. The direct Windows installer has a different path.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Desktop sync client; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
  source_party: first-party
- name: macOS
  scope: Desktop sync client; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
  source_party: first-party
- name: Linux
  scope: Desktop sync client; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
  source_party: first-party
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
  source_party: first-party
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
  source_party: first-party
indicators:
  binaries:
  - value: Dropbox.exe
    role: Windows Store client process observed in the exact DropboxInc.Dropbox package family; pair with package path.
    source: https://community.dropbox.com/en/discussion/861748/dropbox-desktop-client-failing-with-permissionerror-winerror-2147024891-access-is-denied
    source_party: third-party
  - value: DropboxUpdate.exe
    role: Windows updater named in general vendor guidance; presence in the reviewed Store package was not established.
    detect: false
    source: https://help.dropbox.com/installs/configuring-firewall
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\DropboxInc.Dropbox_
    role: Version-independent Store package prefix for independently observed Dropbox.exe images.
    source: https://community.dropbox.com/en/discussion/861748/dropbox-desktop-client-failing-with-permissionerror-winerror-2147024891-access-is-denied
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Dropbox
      role: Dropbox macOS desktop sync executable observed in a version 250.4.3245 reinstall
      source: https://community.dropbox.com/en/discussion/860632/getting-a-message-stating-dropboxupdater-will-not-open-in-a-future-release-of-macos
      source_party: third-party
    paths:
    - value: /Applications/Dropbox.app/Contents/MacOS/Dropbox
      role: Dropbox macOS desktop executable observed in version 250.4.3245; verify installed build
      source: https://community.dropbox.com/en/discussion/860632/getting-a-message-stating-dropboxupdater-will-not-open-in-a-future-release-of-macos
      source_party: third-party
recent_research: []
---

# Dropbox

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:dropbox:dropbox_desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Dropbox). The reviewed NVD application family identifies Dropbox; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Dropbox](https://www.dropbox.com/) is file sync and sharing platform with desktop integration and mobile access. The desktop client synchronizes selected folders and can expose online-only files through the file manager. Features and OS support can vary by package and plan; see the support table below.

The reviewed Windows chart identity is [Microsoft Store product `9NK4T08DHQ80`](https://apps.microsoft.com/detail/9nk4t08dhq80). Microsoft's live [Windows.Desktop catalog](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9NK4T08DHQ80?market=US&locale=en-US&deviceFamily=Windows.Desktop) maps it to `DropboxInc.Dropbox_xbfy0k16fey96`. This distinguishes the Store package from the separate direct Windows installer and from browser-only Dropbox use.

## Operating system support

The vendor [lists](https://help.dropbox.com/installs/system-requirements) native desktop sync clients for **Windows, macOS, and Linux**, plus Android and iOS mobile apps. The detection evidence in this card covers the exact Windows Store package and a separately observed macOS desktop executable. Linux and mobile installation footprints were not reviewed for this chart item. Platform support does not mean every Dropbox edition uses the same package, process, or folder.

## Endpoint footprint

Two [user-supplied Dropbox Store-client crash traces](https://community.dropbox.com/en/discussion/861748/dropbox-desktop-client-failing-with-permissionerror-winerror-2147024891-access-is-denied) report `Dropbox.exe` at `C:\Program Files\WindowsApps\DropboxInc.Dropbox_266.4.3911.0_x64__xbfy0k16fey96\Dropbox.exe`; an [earlier trace](https://community.dropbox.com/en/discussion/847813/i-keep-seeing-a-couldnt-start-dropbox-error-message-on-windows-11) reports the same package and image at version 233.4.4938. The catalog pairs this executable with the version-independent Store package prefix. The vendor also [names `DropboxUpdate.exe`](https://help.dropbox.com/installs/configuring-firewall), but its exact Store-package location was not established, so it remains context only. The direct Windows installer may use `C:\Program Files (x86)\Dropbox\Client\`; do not combine that path with this Store-specific chart evidence. Verify the package family, image path, version, and signature on a live endpoint.

On macOS, a [Dropbox Community reinstall report](https://community.dropbox.com/en/discussion/860632/getting-a-message-stating-dropboxupdater-will-not-open-in-a-future-release-of-macos) records the version 250.4.3245 `Dropbox` Mach-O executable at `/Applications/Dropbox.app/Contents/MacOS/Dropbox`. This user-submitted evidence is corroborated for the app bundle by a [Dropbox moderator's installation guidance](https://community.dropbox.com/en/discussion/comment/856580). The same report describes an updater copied from an older Mac; that updater is not a reliable current-product presence indicator.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The [Dropbox company page](https://www.dropbox.com/about/) says Drew Houston co-founded the company in **2007**. The company's [2026 Form 10-K](https://investors.dropbox.com/static-files/462f7882-0442-481c-ae36-69f7f4bad396) says Dropbox, Inc. was incorporated in Delaware in **May 2007** as Evenflow, Inc., renamed in 2009, and has principal offices in San Francisco, California, **United States**. These are publisher facts, not the release date of the Store package. The [official product site](https://www.dropbox.com/) and [Store listing](https://apps.microsoft.com/detail/9nk4t08dhq80) provide current logo and iconography references. Confirm the contracting entity and any reseller relationship during intake.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Personal accounts, external shares, or sync of sensitive folders can bypass approved data boundaries. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Synchronized files, sharing links, collaboration metadata, and account identifiers. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-28 through 2026-12-28 UTC and associated with the mapped CPE family; checked 2026-12-28T16:38:36Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No six-month security or malware report was verified as a finding against this exact Windows Store package during this review. Check current vendor advisories and independent reporting before relying on this list.

## Sources

- [Microsoft Store product 9NK4T08DHQ80](https://apps.microsoft.com/detail/9nk4t08dhq80) (First party)
- [Microsoft live Windows.Desktop catalog package-family mapping](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9NK4T08DHQ80?market=US&locale=en-US&deviceFamily=Windows.Desktop) (First party; reviewed 2026-12-28 UTC)
- [Dropbox Store-client crash trace with executable and package path](https://community.dropbox.com/en/discussion/861748/dropbox-desktop-client-failing-with-permissionerror-winerror-2147024891-access-is-denied) (Third-party user report on vendor forum)
- [Second historical Store-client trace](https://community.dropbox.com/en/discussion/847813/i-keep-seeing-a-couldnt-start-dropbox-error-message-on-windows-11) (Third-party user report on vendor forum)
- [Vendor desktop OS requirements](https://help.dropbox.com/installs/system-requirements) (First party)
- [Vendor Windows process and firewall guidance](https://help.dropbox.com/installs/configuring-firewall) (First party)
- [macOS executable path report](https://community.dropbox.com/en/discussion/860632/getting-a-message-stating-dropboxupdater-will-not-open-in-a-future-release-of-macos) (Third-party user report on vendor forum)
- [Dropbox company founding information](https://www.dropbox.com/about/) (First party)
- [Dropbox 2026 Form 10-K, legal incorporation and country](https://investors.dropbox.com/static-files/462f7882-0442-481c-ae36-69f7f4bad396) (First party)
