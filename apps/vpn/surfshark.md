---
title: Surfshark
slug: surfshark
category: vpn
summary: Commercial VPN desktop client that manages encrypted tunnels and account-based privacy features.
vendor: Surfshark B.V.
website: https://surfshark.com/
chart_aliases:
- source_type: linux
  source_id: com.surfshark.Surfshark
  name: Surfshark
  identity_source: https://flathub.org/apps/com.surfshark.Surfshark
  corroboration_source: https://github.com/flathub/com.surfshark.Surfshark/blob/master/com.surfshark.Surfshark.yaml
  scope_note: Exact Flathub com.surfshark.Surfshark Linux desktop package; no other distribution is implied by these
    endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact com.surfshark.Surfshark Flathub desktop Flatpak. Other Linux distribution builds can have different
    paths.
  source: https://flathub.org/apps/com.surfshark.Surfshark
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://surfshark.com/download
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://surfshark.com/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: surfshark
      role: Vendor application executable invoked by exact Flatpak launch script
      source: https://github.com/flathub/com.surfshark.Surfshark/blob/master/com.surfshark.Surfshark.yaml
      source_party: third-party
    paths:
    - value: /app/opt/Surfshark/surfshark
      role: Vendor app launched by the installed Flatpak wrapper
      source: https://github.com/flathub/com.surfshark.Surfshark/blob/master/com.surfshark.Surfshark.yaml
      source_party: third-party
    - value: /app/bin/surfshark
      role: Flatpak zypak launch wrapper; context only
      source: https://github.com/flathub/com.surfshark.Surfshark/blob/master/com.surfshark.Surfshark.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/com.surfshark.Surfshark/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'Security update: September 2026 incident report'
  url: https://surfshark.com/blog/security-update-september-2026-incident-report
  published_utc: '2026-09-09'
  scope_note: Vendor report about unauthorized access to internal test and proxy environments; publisher says production
    VPN and customer data were unaffected.
- title: Surfshark VPN says hackers breached internal testing, proxy servers
  url: https://www.bleepingcomputer.com/news/security/surfshark-vpn-says-hackers-breached-internal-testing-proxy-servers/
  published_utc: '2026-09-10'
  scope_note: Independent reporting on vendor incident and build-related credentials; no published alteration of
    this client package.
---

# Surfshark

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Surfshark). The reviewed NVD search returned no exact current CPE for Surfshark scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/com.surfshark.Surfshark) identifies `com.surfshark.Surfshark` as a Linux desktop package. [Its package manifest](https://github.com/flathub/com.surfshark.Surfshark/blob/master/com.surfshark.Surfshark.yaml) supplies the executable build and launch scope. Surfshark is an account-based VPN client with network routing, ad-blocking and optional privacy features. This Flathub build unpacks the publisher’s Linux Debian package and adds a wrapper, while its NetworkManager integration can modify the host’s network connection state through system D-Bus.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**, **macOS**. This card's endpoint selectors cover only the Linux Flathub package `com.surfshark.Surfshark`. Surfshark publishes Windows and macOS clients. Those channels require their own process, path and signer review; the Linux Flatpak does not establish them.

## Endpoint footprint

The exact manifest unpacks a Surfshark `.deb`, copies its `opt` tree into `/app`, installs `/app/bin/surfshark`, and defines that wrapper to invoke `zypak-wrapper /app/opt/Surfshark/surfshark`. The native app path is the narrowest process selector. The manifest also permits access to `org.freedesktop.NetworkManager`, so a VPN connection can produce NetworkManager and routing changes.

Reviewed Linux process or launch evidence: `surfshark`. Reviewed package paths: `/app/opt/Surfshark/surfshark`, `/app/bin/surfshark`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/com.surfshark.Surfshark/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Normal use authenticates to Surfshark and connects to selected VPN gateways. Gateway IPs and DNS behavior vary by location, protocol and account configuration, and tunnel traffic may obscure ultimate destinations. Do not use a single base domain or gateway IP to prove installation; correlate the app path, Flatpak ref, NetworkManager events and tunnel state.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/com.surfshark.Surfshark/blob/master/com.surfshark.Surfshark.yaml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

Surfshark B.V. operates the commercial VPN service, its account and support sites, and the blue wave/shark branding shown on Flathub. The exact Flatpak repackages vendor Debian binaries; that package identity is narrower than all Surfshark offerings. The [Flathub listing](https://flathub.org/apps/com.surfshark.Surfshark) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** A VPN changes routing, DNS and egress visibility and may bypass network controls. It handles account credentials and routes potentially sensitive traffic through a third-party infrastructure provider. A September 2026 internal-test-server incident also warrants supply-chain and audit follow-up.

**Questions and evidence to request.** Obtain DPA and subprocessors, jurisdiction and retention terms, no-logs audit scope, gateway and protocol inventory, split-tunnel policy, NetworkManager privileges, incident report and remediation evidence, and the status of the promised independent follow-up audit.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

[Surfshark’s September 2026 incident report](https://surfshark.com/blog/security-update-september-2026-incident-report) describes unauthorized access to an internal test server and isolated proxy. [BleepingComputer’s follow-up](https://www.bleepingcomputer.com/news/security/surfshark-vpn-says-hackers-breached-internal-testing-proxy-servers/) covers the disclosed build-related credential exposure. Surfshark says customer data, production VPN services and client apps were not affected; the sources do not identify this exact Flatpak as compromised.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/com.surfshark.Surfshark) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/com.surfshark.Surfshark/blob/master/com.surfshark.Surfshark.yaml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Publisher product page](https://surfshark.com/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://surfshark.com/download) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Upstream macOS availability](https://surfshark.com/download) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Vendor incident report](https://surfshark.com/blog/security-update-september-2026-incident-report) (First party; September 2026 incident details and remediation; reviewed 2026-12-28 UTC)
- [Third-party incident report](https://www.bleepingcomputer.com/news/security/surfshark-vpn-says-hackers-breached-internal-testing-proxy-servers/) (Third party; independent incident coverage; reviewed 2026-12-28 UTC)
