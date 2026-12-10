---
title: CotEditor
slug: coteditor
category: productivity
summary: Native macOS plain-text and source-code editor with syntax modes, Unicode tools, and scriptable workflows.
vendor: CotEditor Project
website: https://coteditor.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Mac App Store application ID 1024640650; a separately downloadable build shares the product and bundle identity but has a different updater.
  source: https://github.com/coteditor/CotEditor
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: CotEditor
      role: Native editor process observed at the application-bundle executable path; verify the App Store receipt to distinguish distribution channel.
      source: https://github.com/coteditor/CotEditor/issues/2142
      source_party: third-party
    paths:
    - value: /Applications/CotEditor.app/Contents/MacOS/CotEditor
      role: Observed application-bundle executable path; Homebrew and App Store distributions can share this path.
      source: https://atsum.in/mac/ditto-arch/
      source_party: third-party
    - value: /Applications/CotEditor.app
      role: Standard app-bundle path observed in an independent Mac installation guide.
      source: https://wakabamac.blog95.fc2.com/?cat=8&page=2
      source_party: third-party
recent_research: []
---

# CotEditor

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CotEditor). NVD exact CotEditor and CotEditor Project searches returned no product CPE for the reviewed Mac application.

## Application brief

[CotEditor](https://coteditor.com/) is a native macOS text editor for code, Markdown, notes, and other plain-text content. Its [Mac App Store listing](https://apps.apple.com/us/app/coteditor/id1024640650) describes syntax highlighting, regular-expression search and replace, encoding and line-ending controls, scriptability, and a folder sidebar. The [project repository](https://github.com/coteditor/CotEditor) links **exact App Store ID 1024640650** and says the current app is written in Swift, sandboxed, and built with hardened runtime. CotEditor reads and edits local documents; files can be sensitive source code or configuration, but the application itself is not evidence that data was sent externally.

## Operating system support

The reviewed product is **macOS only**. The current [project repository](https://github.com/coteditor/CotEditor) lists its release requirement as macOS Tahoe 26 or later; older CotEditor releases support earlier macOS versions. There is no Windows or Linux CotEditor client in this brief. The Mac App Store and direct-download builds are the same editor product, but their update channels differ, so inspect the installed receipt for channel attribution.

## Endpoint footprint

An [August 2026 project issue](https://github.com/coteditor/CotEditor/issues/2142) shows a running `CotEditor` process and executable under a Homebrew-managed `CotEditor.app`. A separate [2026 Mac binary example](https://atsum.in/mac/ditto-arch/) shows `/Applications/CotEditor.app/Contents/MacOS/CotEditor` and both arm64 and x86_64 slices. The project [FAQ](https://coteditor.com/news/2015/CotEditor_2.2.0) says the App Store and direct builds share editor functionality, while update mechanisms differ. These observations establish a product-level macOS process and path, but the path alone cannot distinguish the App Store edition from a direct release. Inspect `com.coteditor.CotEditor`, `_MASReceipt`, build version, and the local signature for exact package attribution. The app may also maintain sandbox data under `~/Library/Containers/com.coteditor.CotEditor`; this is contextual evidence, not an executable detection path.

## Network telemetry

The project's [privacy policy](https://coteditor.com/privacy.html) says CotEditor does not collect personal data or access the user's document contents. Its release source includes a separate updater for non-Store builds; Store updates use Apple distribution. The reviewed sources do not establish a stable CotEditor-exclusive network destination. Network traffic to Apple, GitHub, or the product site by itself cannot prove the editor was installed or that a document was opened.

## Signing certificates

A [third-party binary inventory](https://desktopinsights.com/apps/coteditor) reports **Developer ID Application: Mineko IMANISHI (HT3Z3A72WZ)** for a sampled macOS distribution build. That sample is not proof of the current Mac App Store leaf certificate or signature chain. The Store lists Mineko IMANISHI as developer; capture `codesign` details and receipt from the installed build before enforcing a signer rule.

## Company and iconography

The [project history](https://coteditor.com/contact) says CotEditor was created in **2004** by `nakamuxu`, became open source in 2010, and is now organized by Mineko Imanishi. This is a project start, not a corporation's founding date. A country of legal origin for the project was not established from the reviewed sources. The [official site](https://coteditor.com/) and [Store listing](https://apps.apple.com/us/app/coteditor/id1024640650) show the current editor icon; compare bundle ID and code signature instead of relying on icon appearance.

## Analyst notes

The generated process and path hunts indicate the CotEditor product family on macOS. They do not prove the Mac App Store channel, a document write, or outbound sharing. Correlate process path with bundle ID, receipt, signature, opened-file events, and file classification. A `cot` command-line helper may be separately installed and is not treated as the GUI process here.

## TPRM intake considerations

**Potential risk.** CotEditor can open and modify source code, secrets in text files, and business documents. User scripts and text transformations can act on local files. A direct-download update channel and a Mac App Store channel have different release and package verification paths.

**Questions and evidence to request.** Confirm approved release channel and version, package signature and update owner, whether scripts are permitted, allowed document locations, controls for sensitive files, logging for document edits, backup/recovery of settings and documents, and the project's security-reporting route. The [project security policy](https://github.com/coteditor/CotEditor/blob/main/SECURITY.md) directs private vulnerability reports through GitHub.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:33:33Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report in the reviewed six-month window was verified as describing malware, exploitation, or a security incident specific to CotEditor. General attacks against text editors or macOS are not attributed to this product.

## Sources

- [CotEditor repository and exact Mac App Store ID](https://github.com/coteditor/CotEditor) (First party; identity, OS, architecture, sandbox; reviewed 2026-12-10 UTC)
- [Mac App Store listing](https://apps.apple.com/us/app/coteditor/id1024640650) (Third party; publisher and capabilities; reviewed 2026-12-10 UTC)
- [CotEditor release-channel FAQ](https://coteditor.com/news/2015/CotEditor_2.2.0) (First party; App Store and direct-build scope; reviewed 2026-12-10 UTC)
- [2026 CotEditor process observation](https://github.com/coteditor/CotEditor/issues/2142) (Third party; executable name and Homebrew path; reviewed 2026-12-10 UTC)
- [2026 CotEditor application path](https://atsum.in/mac/ditto-arch/) (Third party; bundle executable path; reviewed 2026-12-10 UTC)
- [CotEditor privacy policy](https://coteditor.com/privacy.html) (First party; data handling; reviewed 2026-12-10 UTC)
- [CotEditor history and project team](https://coteditor.com/contact) (First party; project start; reviewed 2026-12-10 UTC)
- [Sampled macOS signer](https://desktopinsights.com/apps/coteditor) (Third party; direct release signer scope; reviewed 2026-12-10 UTC)
