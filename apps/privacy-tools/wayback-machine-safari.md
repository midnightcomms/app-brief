---
title: Wayback Machine for Safari
slug: wayback-machine-safari
category: privacy-tools
summary: Internet Archive's Mac App Store Safari extension for finding archived pages and submitting pages to the Wayback Machine.
vendor: Internet Archive
website: https://apps.apple.com/us/app/wayback-machine/id1472432422
updated: '2026-12-30'
updated_utc: '2026-12-30T00:12:33Z'
supported_os:
- name: macOS
  scope: Apple Mac App Store item 1472432422 is a mac-software package with bundle ID archive.org.waybackmachine.mac; the reviewed executable is its Safari extension, not a standalone browser.
  source: https://itunes.apple.com/lookup?id=1472432422&country=us
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Wayback Machine Extension
      role: Embedded Safari app-extension executable; require its fully observed image path when extension execution is visible in process telemetry
      image_path_guard: /Applications/Wayback Machine.app/Contents/PlugIns/Wayback Machine Extension.appex/Contents/MacOS/Wayback Machine Extension
      source: https://derflounder.wordpress.com/2025/09/06/managing-safari-extensions-on-macos-sequoia-using-blueprints-in-jamf-pro/
      source_party: third-party
    paths:
    - value: /Applications/Wayback Machine.app/Contents/PlugIns/Wayback Machine Extension.appex/Contents/MacOS/Wayback Machine Extension
      role: Executable path captured by a product-specific codesign inspection; extension layout and location may vary with installation
      source: https://derflounder.wordpress.com/2025/09/06/managing-safari-extensions-on-macos-sequoia-using-blueprints-in-jamf-pro/
      source_party: third-party
      detect: false
    - value: /Applications/Wayback Machine.app
      role: Observed host app bundle containing the Safari extension; presence does not establish an enabled extension
      source: https://derflounder.wordpress.com/2025/09/06/managing-safari-extensions-on-macos-sequoia-using-blueprints-in-jamf-pro/
      source_party: third-party
      detect: false
recent_research: []
---

# Wayback Machine for Safari

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Wayback%20Machine%20Safari). Live NVD search returned no exact product CPE for the Internet Archive Mac Safari app; website and backend findings have separate scope.

## Application brief

The [Internet Archive's Mac App Store Wayback Machine item](https://apps.apple.com/us/app/wayback-machine/id1472432422) installs a Safari extension for viewing past captures of a page, searching older or newer snapshots, finding an archived page after a 404, and sending pages to Save Page Now. Depending on user settings, it can save or check pages while browsing. [Apple's lookup record](https://itunes.apple.com/lookup?id=1472432422&country=us) classifies item 1472432422 as `mac-software`, names Internet Archive as publisher, and gives the host bundle ID `archive.org.waybackmachine.mac`. That identity is specific to this Safari package; a visit to `web.archive.org` or use of another browser extension does not prove it is installed.

## Endpoint footprint

A [Mac administration guide using this exact App Store extension](https://derflounder.wordpress.com/2025/09/06/managing-safari-extensions-on-macos-sequoia-using-blueprints-in-jamf-pro/) records a `codesign -dv` inspection of `/Applications/Wayback Machine.app/Contents/PlugIns/Wayback Machine Extension.appex`. The output identifies executable `/Applications/Wayback Machine.app/Contents/PlugIns/Wayback Machine Extension.appex/Contents/MacOS/Wayback Machine Extension`, extension identifier `archive.org.waybackmachine.mac.extension`, and Team ID `ZSFX78H3ZT`. The extension identifier is a child of Apple's current host bundle ID. The generated process hunt requires the exact observed extension image path; it may produce no event when Safari does not launch the extension executable separately or the package is installed under a different Applications location.

The guide's 2025 path and signature observation should be rechecked against Apple's current 3.3 build. Confirm Safari's extension management state, app receipt, bundle and extension IDs, and current signature. A bundle or extension executable on disk does not prove the user enabled automatic saving or granted all-sites access.

## Network telemetry

The extension can request archives and submit pages to the Wayback Machine service, but the reviewed material does not establish a package-exclusive DNS hostname. A visit to `web.archive.org` is common browser activity and is not a reliable installation detector. No network-domain query is emitted. Correlate Safari extension state and process-scoped requests before attributing web traffic to this package.

## Signing certificates

The product-specific [codesign inspection](https://derflounder.wordpress.com/2025/09/06/managing-safari-extensions-on-macos-sequoia-using-blueprints-in-jamf-pro/) observed Team ID **ZSFX78H3ZT** for the embedded extension. That is a historical Team ID observation, not the current leaf certificate subject, serial, fingerprint, or chain. Apple names **Internet Archive** as Store developer. Verify the installed host and extension signatures before using a signer-based rule; no current certificate is asserted.

## Company and iconography

The [Internet Archive](https://archive.org/about/) is a United States nonprofit digital library founded in **1996**; its [public nonprofit record](https://www.charitynavigator.org/ein/943242767) documents its San Francisco address and purpose. The Wayback Machine is one of its services. The Mac App Store listing shows the Wayback Machine clock and archive branding, which may help a manual inventory review but cannot authenticate the package without matching the Apple ID, bundle ID, and signature.

## Analyst notes

Browser archive extensions can expose page URLs to an archive service when a user saves or checks a page. Review the exact extension permission and auto-save configuration before enabling this package for sensitive internal browsing. Investigate unexpected saves through Safari history, extension configuration, and service-side records, while accounting for ordinary manual Wayback browsing.

## TPRM intake considerations

**Potential risk.** Automatic page checking or saving can disclose URLs and potentially page content outside the organization. Safari extension permissions, private-browsing behavior, account use, retention of public captures, and controls for internal or confidential pages are central to an intake review.

**Questions and evidence to request.** Determine whether Save Page Now and Auto Save are enabled, which sites the extension can access, whether private browsing is allowed, how managed Safari policies constrain it, how credentials or account identifiers are handled, what pages are excluded, data retention and removal routes for submitted pages, incident reporting, update cadence, signature validation, and offboarding steps for both app and extension.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-30 through 2026-12-30 UTC; checked 2026-12-30T00:11:30Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed story published in the past six months was verified as specifically discussing this Mac App Store extension binary. Internet Archive service incidents need separate product-scope analysis before linking them to this package.

## Sources

- [Apple lookup for exact Mac Store ID and host bundle](https://itunes.apple.com/lookup?id=1472432422&country=us) (Third party)
- [Internet Archive Mac App Store product listing](https://apps.apple.com/us/app/wayback-machine/id1472432422) (First-party product description via Apple)
- [Product-specific Mac extension path and codesign inspection](https://derflounder.wordpress.com/2025/09/06/managing-safari-extensions-on-macos-sequoia-using-blueprints-in-jamf-pro/) (Third party; 2025 path, extension ID, Team ID)
- [Internet Archive nonprofit record](https://www.charitynavigator.org/ein/943242767) (Third party; founding year, San Francisco address)
- [NVD Safari app CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Wayback%20Machine%20Safari) (Third party)
