---
title: The Unarchiver
slug: the-unarchiver
category: archive-tools
summary: MacPaw's macOS archive extractor for ZIP, RAR, 7z, Tar, older formats, and disk images.
vendor: MacPaw Way Ltd
website: https://macpaw.com/the-unarchiver
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: macOS
  scope: Mac App Store desktop app 425424353; the separate iOS Archives app and non-Store downloads have different identities.
  source: https://apps.apple.com/us/app/the-unarchiver/id425424353?mt=12
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: The Unarchiver
      role: Main app process in a user-supplied crash log after installation from the Mac App Store
      source: https://apple.stackexchange.com/questions/406980/apps-installed-from-app-store-do-not-work
      source_party: third-party
    paths:
    - value: /Applications/The Unarchiver.app/Contents/MacOS/The Unarchiver
      role: App Store installed bundle executable path in the same crash log; confirm bundle ID cx.c3.theunarchiver
      source: https://apple.stackexchange.com/questions/406980/apps-installed-from-app-store-do-not-work
      source_party: third-party
recent_research:
- title: 'Contagious Interview steps outside the developer workflow'
  url: https://www.jamf.com/blog/contagious-interview-trojanized-macos-installers/
  published_utc: '2026-09-03'
  scope_note: Jamf found unsigned malicious DMG and PKG installers impersonating The Unarchiver; this is not evidence that the legitimate App Store build was compromised.
---

# The Unarchiver

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=The+Unarchiver). Historical CVE-2023-46270 names MacPaw The Unarchiver before 4.3.6, but no current exact CPE family was verified for the Mac App Store package.

## Application brief

The [Mac App Store listing](https://apps.apple.com/us/app/the-unarchiver/id425424353?mt=12) identifies The Unarchiver as a macOS utility that extracts ZIP, RAR/RAR5, 7z, Tar, Gzip, Bzip2, StuffIt, LZH, ARJ, ISO, BIN, and other formats. It attempts to infer filename encodings so extracted filenames remain readable. MacPaw's [product page](https://macpaw.com/the-unarchiver) and [terms](https://macpaw.com/legal/the-unarchiver-terms-of-use) describe a free local extraction tool rather than a managed storage or backup service. The product handles untrusted archive metadata and output paths, so archive parsing and extraction behavior are the main security surfaces.

## Endpoint footprint

A [2020 user-supplied crash report from an App Store installation](https://apple.stackexchange.com/questions/406980/apps-installed-from-app-store-do-not-work) records the process `The Unarchiver`, bundle identifier `cx.c3.theunarchiver`, and executable path `/Applications/The Unarchiver.app/Contents/MacOS/The Unarchiver`. The report demonstrates an exact Mac App Store bundle layout, but its age and a certificate-revocation error on that user's old High Sierra system do not describe current builds. Corroborate a hunt with the bundle ID, installed version, source channel, code-signing result, and archive-open event. A similarly named archive tool or a malicious lookalike bundle is not this product.

## Operating system support

The [App Store listing](https://apps.apple.com/us/app/the-unarchiver/id425424353?mt=12) says **Only for Mac**, and its listed minimum macOS version is 10.13. MacPaw points iPhone and iPad users to a separate Archives app, which is not represented by this card. No Windows or Linux version of this exact product was established.

## Network telemetry

Archive extraction itself is local. The [App Store change log](https://apps.apple.com/us/app/the-unarchiver/id425424353?mt=12) says product-usage analytics and a survey were added in 2025, and MacPaw's [privacy policy](https://macpaw.com/legal/the-unarchiver-privacy-policy) describes analytics and service-provider classes. Those sources do not establish a stable app-specific hostname or a default traffic volume. No domain-only detector is emitted; investigate process-attributed connections in context of consent, version, and user action. Do not treat Jamf's malicious staging IPs as legitimate The Unarchiver endpoints.

## Signing certificates

The [App Store](https://apps.apple.com/us/app/the-unarchiver/id425424353?mt=12) names MacPaw Way Ltd as developer. A [third-party binary analysis](https://desktopinsights.com/apps/the-unarchiver?platform=macos) reports a Developer ID Application signer named **MacPaw Way Ltd** with team ID `S8EX82NJP6`, but it does not identify whether the analyzed sample came from the Mac App Store or a separate download. No current App Store certificate subject, serial, fingerprint, or expiry was verified. The 2020 revoked-signature report is a historical compatibility observation, not a finding that current releases are unsigned or revoked.

## Company and iconography

The [Store developer](https://apps.apple.com/us/app/the-unarchiver/id425424353?mt=12) and [product terms](https://macpaw.com/legal/the-unarchiver-terms-of-use) name MacPaw Way Ltd, registration `HE 428214`. A [Cyprus company registry mirror](https://companiesregistry.cy/company-details/macpaw-way-ltd-428214/) records its 23 November 2021 Cyprus registration. The broader [MacPaw brand says it began in 2008 in Kyiv, Ukraine](https://cms-static.macpaw.com/csr), and [MacPaw announced acquisition of The Unarchiver in 2017](https://macpaw.com/news/macpaw-bought-unarchiver). Thus the Store seller's Cyprus registration, the brand's Ukrainian origin, and the product's earlier history are different dates and entities. Use the [Store listing](https://apps.apple.com/us/app/the-unarchiver/id425424353?mt=12) as the current icon reference.

## Analyst notes

Presence of the app does not prove an archive was extracted. Review Finder open events, file creation under the chosen destination, quarantine attributes, signer, and source of the archive. [CVE-2023-46270](https://nvd.nist.gov/vuln/detail/CVE-2023-46270) concerned missing quarantine attributes in versions before 4.3.6; verify the installed release before applying that historical issue. [Jamf's September 2026 research](https://www.jamf.com/blog/contagious-interview-trojanized-macos-installers/) names The Unarchiver among apps impersonated by unsigned malicious DMG/PKG installers. For a lookalike, do not infer legitimacy from the icon or filename; inspect download provenance, signature, bundle identifier, and hidden executable behavior.

## TPRM intake considerations

**Potential risk.** Untrusted archives can contain path tricks, symlinks, nested content, scripts, or malicious payloads. Local extraction can create files outside an expected folder if a vulnerable parser or extraction filter is used. The vendor also describes product-usage analytics, and a [December 2026 MacPaw notice](https://macpaw.com/news/security-incident-update) reports unauthorized access to some internal code repositories and some user or team information; it says no code or app tampering was found. That vendor event is relevant intake context but is not evidence that this Mac App Store app was compromised.

**Questions and evidence to request.** Verify accepted archive formats, source-channel and update controls, Gatekeeper and quarantine policy, notarization or Store receipt, current signer/team ID, version inventory, sandbox entitlements, analytics choices, privacy terms, incident-notification process, and archive retention. Ask how users safely handle archives from unknown senders and how extracted executables are scanned. Confirm whether the contracting entity is MacPaw Way Ltd and how it relates to MacPaw affiliates and subprocessors.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T02:50:35Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Contagious Interview steps outside the developer workflow](https://www.jamf.com/blog/contagious-interview-trojanized-macos-installers/) (Third party, 2026-09-03). Jamf Threat Labs identified unsigned malicious installers impersonating The Unarchiver among other Mac apps. The activity concerns lookalike distribution, not a verified compromise of the legitimate Mac App Store build.

## Sources

- [The Unarchiver Mac App Store identity, features, icon, and platform](https://apps.apple.com/us/app/the-unarchiver/id425424353?mt=12) (Third party; Store metadata)
- [MacPaw product overview](https://macpaw.com/the-unarchiver) (First party)
- [MacPaw product terms and legal seller](https://macpaw.com/legal/the-unarchiver-terms-of-use) (First party)
- [MacPaw product privacy policy](https://macpaw.com/legal/the-unarchiver-privacy-policy) (First party)
- [App Store bundle process/path crash report](https://apple.stackexchange.com/questions/406980/apps-installed-from-app-store-do-not-work) (Third party, user diagnostic)
- [Third-party product binary signing analysis](https://desktopinsights.com/apps/the-unarchiver?platform=macos) (Third party; channel unverified)
- [MacPaw acquisition announcement](https://macpaw.com/news/macpaw-bought-unarchiver) (First party)
- [MacPaw Ukrainian founding context](https://cms-static.macpaw.com/csr) (First party)
- [MacPaw Way Ltd Cyprus registry mirror](https://companiesregistry.cy/company-details/macpaw-way-ltd-428214/) (Third party)
- [Jamf Threat Labs lookalike-installer research](https://www.jamf.com/blog/contagious-interview-trojanized-macos-installers/) (Third party)
- [MacPaw December 2026 vendor incident notice](https://macpaw.com/news/security-incident-update) (First party)
- [Historical CVE-2023-46270](https://nvd.nist.gov/vuln/detail/CVE-2023-46270) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=The+Unarchiver) (Third party)
