---
title: Element Desktop
slug: element
category: collaboration
summary: Matrix-based desktop messaging client for rooms, encrypted conversations and file sharing.
vendor: Element Creations Ltd
website: https://element.io/
chart_aliases:
- source_type: linux
  source_id: im.riot.Riot
  name: Element
  identity_source: https://flathub.org/apps/im.riot.Riot
  corroboration_source: https://github.com/flathub/im.riot.Riot/blob/master/im.riot.Riot.yaml
  scope_note: Exact Flathub im.riot.Riot Linux desktop package; no other distribution is implied by these endpoint
    selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact im.riot.Riot Flathub desktop Flatpak. Other Linux distribution builds can have different paths.
  source: https://flathub.org/apps/im.riot.Riot
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://element.io/download
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://element.io/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: element-desktop
      role: Native Electron executable invoked by the exact Flatpak wrapper
      source: https://github.com/flathub/im.riot.Riot/blob/master/element.sh
      source_party: first-party
    paths:
    - value: /app/Element/element-desktop
      role: Vendor tarball executable invoked by element.sh
      source: https://github.com/flathub/im.riot.Riot/blob/master/element.sh
      source_party: first-party
    - value: /app/bin/element
      role: Flatpak shell wrapper; context only
      source: https://github.com/flathub/im.riot.Riot/blob/master/element.sh
      source_party: first-party
      detect: false
    - value: ~/.var/app/im.riot.Riot/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: A malicious homeserver can inject HTML in Element Web using its homepage
  url: https://github.com/element-hq/element-web/security/advisories/GHSA-wrcp-5v3v-3j6v
  published_utc: '2026-07-20'
  scope_note: Maintainer GHSA names Element Desktop before 1.12.22 as an affected package, while the NVD CVE
    description names Element Web; treat Desktop applicability as a component-scoped advisory until independently resolved.
---

# Element Desktop

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:matrix:element:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Element+Desktop). NVD Matrix Element family spans web and desktop editions. A CVE may be web-only; check edition and affected version against this Linux desktop Flatpak.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/im.riot.Riot) identifies `im.riot.Riot` as a Linux desktop package. [Its package manifest](https://github.com/flathub/im.riot.Riot/blob/master/im.riot.Riot.yaml) supplies the executable build and launch scope. Element Desktop is an Electron-packaged Matrix client for team rooms, direct messages, calls and file sharing. It can connect to an organization’s selected Matrix homeserver rather than only to a fixed vendor service. The legacy Flatpak ID `im.riot.Riot` still identifies the current Element-branded desktop package.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**, **macOS**. This card's endpoint selectors cover only the Linux Flathub package `im.riot.Riot`. The vendor download page lists Windows, macOS and Linux. This review establishes only the Linux Flatpak image; native Windows/macOS process, path and signer evidence are a separate gap.

## Endpoint footprint

The exact manifest installs `/app/bin/element` as a launcher and copies the vendor Element Desktop tarball under `/app/Element`. The reviewed `element.sh` invokes `zypak-wrapper /app/Element/element-desktop`; `element-desktop` is the native image selector. The package grants network, keyring and PipeWire access for messaging, credentials and calls.

Reviewed Linux process or launch evidence: `element-desktop`. Reviewed package paths: `/app/Element/element-desktop`, `/app/bin/element`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/im.riot.Riot/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Element traffic follows the configured Matrix homeserver and identity/media or call services, so destinations may be self-hosted or federated. Use the native process and Flatpak ref with homeserver configuration and network events; a connection to `element.io` alone does not establish installation.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/im.riot.Riot/blob/master/im.riot.Riot.yaml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

Element Creations Ltd publishes Element Desktop and the official download page. The Flathub metadata preserves the former Riot package ID while displaying the current Element logo and product name. The [Flathub listing](https://flathub.org/apps/im.riot.Riot) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Rooms and federation can move messages, files, identities and call media across organizations. Device verification and encryption-key recovery are operational controls, and embedded web content can introduce client-side exposure.

**Questions and evidence to request.** Confirm homeserver owner and hosting region, federation policy, E2EE key backup and device verification, retention and legal hold, file scanning, SSO/MFA, guest access, incident notification and client patch cadence.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-28 through 2026-12-28 UTC and mention this product explicitly; checked 2026-12-28T14:02:43Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-119407](https://nvd.nist.gov/vuln/detail/CVE-2026-119407) | 2026-10-30 | Element Web and Element Desktop before 1.12.32 accept guest credentials from URL fragment parameters in loadSession, allowing remote unauthenticated attackers to log out users and clear local stores. Attackers can lure logged-in users into opening links with guest_user_id and guest_access_token to force an attacker-controlled guest session and destroy… | 7.1 (v4.0, HIGH) |

## Threat intelligence and security research

The [July 2026 maintainer advisory GHSA-wrcp-5v3v-3j6v](https://github.com/element-hq/element-web/security/advisories/GHSA-wrcp-5v3v-3j6v) describes phishing-capable HTML injection through a malicious homeserver. Its package table names Element Desktop before 1.12.22, while the NVD description for CVE-2026-55850 names Element Web only. Keep this as a web-component/Desktop advisory with a source discrepancy, not a confirmed Desktop NVD CVE count. The reviewed Flatpak manifest points to 1.12.38; verify the installed version before any exposure call.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/im.riot.Riot) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/im.riot.Riot/blob/master/im.riot.Riot.yaml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/flathub/im.riot.Riot/blob/master/element.sh) (Third party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://element.io/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://element.io/download) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Upstream macOS availability](https://element.io/download) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Element desktop downloads](https://element.io/download) (First party; Windows, macOS and Linux availability; reviewed 2026-12-28 UTC)
- [Maintainer security advisory](https://github.com/element-hq/element-web/security/advisories/GHSA-wrcp-5v3v-3j6v) (First party; Element Desktop affected and patched versions; reviewed 2026-12-28 UTC)
