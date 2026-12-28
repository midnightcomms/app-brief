---
title: Mozilla VPN
slug: mozilla-vpn
category: vpn
summary: A fast, secure and easy to use VPN. Built by the makers of Firefox
vendor: Mozilla Corporation
website: https://vpn.mozilla.org
chart_aliases:
- source_type: linux
  source_id: org.mozilla.vpn
  name: Mozilla VPN
  identity_source: https://flathub.org/apps/org.mozilla.vpn
  corroboration_source: https://github.com/flathub/org.mozilla.vpn/blob/master/org.mozilla.vpn.yml
  scope_note: Exact ranked Flathub org.mozilla.vpn Linux desktop package; other channels need separate
    endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact org.mozilla.vpn Flathub desktop Flatpak; other distribution builds may use different executable
    paths.
  source: https://flathub.org/apps/org.mozilla.vpn
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://www.mozilla.org/en-US/products/vpn/download/
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://www.mozilla.org/en-US/products/vpn/download/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: mozillavpn
      role: Native executable image
      source: https://github.com/mozilla-mobile/mozilla-vpn-client/blob/46c0995ee3baa736c7e16347039234e26ff8c594/src/cmake/linux.cmake
      source_party: first-party
    paths:
    - value: /app/bin/mozillavpn
      role: Exact installed executable path for this Flatpak
      source: https://github.com/mozilla-mobile/mozilla-vpn-client/blob/46c0995ee3baa736c7e16347039234e26ff8c594/src/cmake/linux.cmake
      source_party: first-party
recent_research: []
---

# Mozilla VPN

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:mozilla:vpn:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mozilla+VPN). NVD Mozilla VPN family contains mobile and desktop editions. Confirm affected platform and version for this Linux Flatpak before attribution.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/org.mozilla.vpn) and [package manifest](https://github.com/flathub/org.mozilla.vpn/blob/master/org.mozilla.vpn.yml) establish the ranked Linux desktop identity. Mozilla VPN is a consumer VPN client that establishes an encrypted network tunnel under an account. The Flatpak declares mozillavpn as its command; upstream Linux CMake packaging installs that target, and this package asks for NetworkManager system-bus access.

## Operating system support

This card covers Linux through the exact Flathub desktop package org.mozilla.vpn. The [publisher platform page](https://www.mozilla.org/en-US/products/vpn/download/) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The manifest declares mozillavpn and builds the upstream source with CMake. Upstream src/cmake/linux.cmake installs the mozillavpn target; the Flatpak /app prefix yields /app/bin/mozillavpn. A separate obfuscator component can also be installed, but is not treated as the primary presence selector here. Confirm the Flatpak ref, installation scope, remote, commit, and process lineage. A process hit is a presence lead, not proof of authorization.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Control-plane traffic and tunnel traffic depend on account and selected relay. A VPN destination or encrypted flow alone is insufficient to identify this installed client; correlate the exact Flatpak ref and process.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Mozilla Corporation profile](https://www.mozilla.org/en-US/foundation/moco/) says the Corporation was established in August 2005 as a subsidiary of the Mozilla Foundation. Its [law-enforcement guidance](https://www.mozilla.org/en-US/about/policy/transparency/guidelines/) says the Corporation is based in California, United States. These are publisher facts, not the VPN product launch date. The [listed VPN icon](https://flathub.org/apps/org.mozilla.vpn) is visual branding, not an endpoint detector.

## Analyst notes

Use the exact Flatpak ID org.mozilla.vpn with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** A VPN can change egress paths and reduce visibility of downstream destinations. Assess overlap with corporate VPN, DNS, logging, split tunneling, and data residency requirements.

**Questions and evidence to request.** Is third-party VPN use approved? Which account, relay regions, DNS settings, and split-tunnel rules are allowed? Who can disconnect or remove it? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-28 through 2026-12-28 UTC and associated with the mapped CPE family; checked 2026-12-28T14:02:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://vpn.mozilla.org) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.mozilla.vpn) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/org.mozilla.vpn/blob/master/org.mozilla.vpn.yml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Upstream executable install rule](https://github.com/mozilla-mobile/mozilla-vpn-client/blob/46c0995ee3baa736c7e16347039234e26ff8c594/src/cmake/linux.cmake) (First party; executable build/install behavior, matched to the manifest source; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://www.mozilla.org/en-US/products/vpn/download/) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
- [Mozilla Corporation profile](https://www.mozilla.org/en-US/foundation/moco/) (First party; August 2005 establishment; reviewed 2026-12-28 UTC)
- [Mozilla legal guidance](https://www.mozilla.org/en-US/about/policy/transparency/guidelines/) (First party; California base; reviewed 2026-12-28 UTC)
