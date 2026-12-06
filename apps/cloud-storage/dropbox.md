---
title: Dropbox
slug: dropbox
category: cloud-storage
summary: File sync and sharing platform with desktop integration and mobile access.
vendor: Dropbox
website: https://www.dropbox.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:13:06Z'
supported_os:
- name: Windows
  scope: Desktop sync client; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
- name: macOS
  scope: Desktop sync client; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
- name: Linux
  scope: Desktop sync client; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://help.dropbox.com/installs/system-requirements
indicators:
  binaries:
  - value: Dropbox.exe
    role: Windows application process
    source: https://help.dropbox.com/installs/configuring-firewall
  - value: DropboxUpdate.exe
    role: Windows application process
    source: https://help.dropbox.com/installs/configuring-firewall
  paths: []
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

## Endpoint footprint

The linked technical source identifies `Dropbox.exe`, `DropboxUpdate.exe` on Windows. [Review the source](https://help.dropbox.com/installs/configuring-firewall) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, a [Dropbox Community reinstall report](https://community.dropbox.com/en/discussion/860632/getting-a-message-stating-dropboxupdater-will-not-open-in-a-future-release-of-macos) records the version 250.4.3245 `Dropbox` Mach-O executable at `/Applications/Dropbox.app/Contents/MacOS/Dropbox`. This user-submitted evidence is corroborated for the app bundle by a [Dropbox moderator's installation guidance](https://community.dropbox.com/en/discussion/comment/856580). The same report describes an updater copied from an older Mac; that updater is not a reliable current-product presence indicator.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Dropbox** brand. The [official product site](https://www.dropbox.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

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

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
