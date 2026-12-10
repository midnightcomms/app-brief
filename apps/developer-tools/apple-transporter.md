---
title: Transporter
slug: apple-transporter
category: developer-tools
summary: Apple's Mac application for validating and delivering app, media, and book packages to its distribution services.
vendor: Apple Inc.
website: https://developer.apple.com/transporter/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Mac App Store application ID 1450874784, current version 1.4.5 at review; separate iTMSTransporter CLI installs may exist.
  source: https://developer.apple.com/transporter/release-notes/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: iTMSTransporter
      role: Bundled command-line transport helper observed inside the installed Mac Transporter.app; may run only during upload
      source: https://stackoverflow.com/questions/79650432/xcrun-itmstransporter-upload-fails-with-osstatus-error-10814
      source_party: third-party
      command_line_marker: /Applications/Transporter.app/Contents/itms/bin/iTMSTransporter
      require_marker: true
    paths:
    - value: /Applications/Transporter.app/Contents/itms/bin/iTMSTransporter
      role: Product-scoped helper path observed in an installed Mac Transporter application
      source: https://stackoverflow.com/questions/79650432/xcrun-itmstransporter-upload-fails-with-osstatus-error-10814
      source_party: third-party
      detect: false
    - value: /Applications/Transporter.app
      role: Apple-documented GUI application installation path
      source: https://support.apple.com/en-in/guide/transporter-app/itcedcb8ed86/mac
      source_party: first-party
      detect: false
recent_research: []
---

# Transporter

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple%20Transporter). NVD returned a historical Transporter 1.9.1 CPE, while the current Mac App Store GUI version is 1.4.5. CVE-2016-7666 is outside the window and no affected-product evidence maps it to current Store app ID 1450874784.

## Application brief

[Transporter](https://developer.apple.com/transporter/release-notes/) is Apple's delivery client for submitting app binaries and other digital content to App Store Connect and related Apple distribution systems. A publisher can drag in packages, run validation, upload multiple files, inspect delivery logs, and track delivery status. The [Mac App Store listing](https://apps.apple.com/us/app/transporter/id1450874784) also describes music, movie, television, and book deliveries. It requires an authorized App Store Connect, iTunes Connect, or encoding-house account. The desktop app and the older standalone `iTMSTransporter` CLI are related but distinct installation channels.

## Operating system support

- **macOS:** Apple [links the Mac Store app](https://developer.apple.com/transporter/release-notes/) with exact ID **1450874784**; its listing requires macOS 10.15 or later. Apple's release notes identify version **1.4.5**, dated 2026-09-08. This is the chart identity.
- **Windows and Linux:** Apple's standalone command-line transport tooling may be available in separate workflows, but the reviewed **Mac App Store GUI** has no Windows or Linux application package. Those CLI installations are not inferred by this chart card.

## Endpoint footprint

Apple's [Transporter guide](https://support.apple.com/en-in/guide/transporter-app/itcedcb8ed86/mac) identifies `/Applications/Transporter.app` as the GUI application path. A [2025 developer trace](https://stackoverflow.com/questions/79650432/xcrun-itmstransporter-upload-fails-with-osstatus-error-10814) shows `iTMSTransporter` resolving inside `/Applications/Transporter.app/Contents/itms/bin/iTMSTransporter`. Older [developer discussion](https://stackoverflow.com/questions/22443425/application-loader-stuck-at-authenticating-with-the-itunes-store-when-uploadin/60844423) independently names that same path. The generated Mac process hunt requires the full bundle-contained helper path, preventing a bare `iTMSTransporter` in Xcode or `/usr/local/itms` from being attributed to this app. The helper may start only during a delivery; absence of its process is not absence of the installed GUI. Confirm the current bundle receipt, main GUI executable, version, and signature on a managed Mac before enforcement.

## Network telemetry

Transporter connects to Apple delivery, identity, validation, and status services when a publisher signs in or submits content. Apple service hostnames are shared with other developer tools, so a destination alone cannot identify this app. Pair connection evidence with the full `Transporter.app` helper path and account activity. Upload payloads may contain unreleased software or media; evaluate transfer scope through Apple account and network logs.

## Signing certificates

The Mac Store lists **Apple Inc.** as seller and developer. No current Transporter 1.4.5 leaf code-signing subject, Team ID, serial, fingerprint, or notarization receipt was sampled in this review. The historical CPE and Store publisher label are not signature evidence. Capture local `codesign` output on the installed bundle before creating signer-based detections.

## Company and iconography

Apple [dates its founding to **1976**](https://www.apple.com/newsroom/2026/03/apple-to-celebrate-50-years-of-thinking-different/), and [investor information](https://investor.apple.com/faq/default.aspx) records California incorporation in 1977, establishing **United States** origin. The Store app shows Apple's stylized package/transport icon; compare the Mac Store ID and signing identity rather than icon appearance when checking authenticity.

## Analyst notes

The path-scoped `iTMSTransporter` event indicates activity from a helper inside Apple's Transporter app bundle. It does not establish a successful submission, what file was delivered, or which Apple account was used. Check Transporter delivery logs and App Store Connect records for those conclusions. Xcode-bundled and separately installed CLI tools can use the same process name, making the path guard essential.

## TPRM intake considerations

**Potential risk.** The application can transmit unreleased software, build artifacts, metadata, media, and release credentials to Apple. Mis-scoped App Store Connect roles or shared credentials could permit unauthorized releases. Local delivery logs and cached credentials may disclose project or account details.

**Questions and evidence to request.** Confirm who may install the app, approved Apple account and team, least-privilege roles, MFA, release approvals, package-signing and provenance process, upload logging, retention of local artifacts, update owner, incident and credential-revocation procedure, and whether the app is needed outside dedicated release machines.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:24:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month report was verified as describing exploitation or malware abuse of the exact Mac App Store Transporter app. General Apple platform advisories and supply-chain stories need product-specific affected-version evidence before attribution.

## Sources

- [Exact Mac App Store identity and app purpose](https://apps.apple.com/us/app/transporter/id1450874784) (First party)
- [Apple Transporter release notes and Store link](https://developer.apple.com/transporter/release-notes/) (First party)
- [Apple GUI application path](https://support.apple.com/en-in/guide/transporter-app/itcedcb8ed86/mac) (First party)
- [2025 developer trace of bundled iTMSTransporter path](https://stackoverflow.com/questions/79650432/xcrun-itmstransporter-upload-fails-with-osstatus-error-10814) (Third party)
- [Independent older bundled-helper path observation](https://stackoverflow.com/questions/22443425/application-loader-stuck-at-authenticating-with-the-itunes-store-when-uploadin/60844423) (Third party)
- [Apple founding date](https://www.apple.com/newsroom/2026/03/apple-to-celebrate-50-years-of-thinking-different/) (First party)
- [California incorporation](https://investor.apple.com/faq/default.aspx) (First party)
- [NVD historical CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple%20Transporter) (Third party)
