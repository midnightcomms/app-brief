---
title: Tailscale
slug: tailscale
category: vpn
summary: Identity-based mesh VPN client that joins a macOS device to a private tailnet.
vendor: Tailscale
website: https://tailscale.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: macOS
  scope: Mac App Store Network Extension variant, App Store ID 1475387142 and bundle io.tailscale.ipn.macos; standalone and CLI-only variants differ.
  source: https://tailscale.com/docs/concepts/macos-variants
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: controlplane.tailscale.com
    role: Tailscale coordination/control-plane service; shared by clients and not unique to the macOS App Store package
    source: https://tailscale.com/docs/reference/faq/firewall-ports
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Tailscale
      role: Mac App Store GUI and bundled command-line executable
      source: https://github.com/tailscale/tailscale/issues/6135
      source_party: third-party
    - value: IPNExtension
      role: Mac App Store Network Extension daemon process; distinguish from standalone macsys extension
      source: https://tailscale.com/docs/reference/tailscaled
      source_party: first-party
    paths:
    - value: /Applications/Tailscale.app/Contents/MacOS/Tailscale
      role: Observed App Store variant GUI executable; location can differ if an administrator moves the bundle
      source: https://github.com/tailscale/tailscale/issues/6135
      source_party: third-party
recent_research:
- title: 'TS-2026-013: Leaked eMudhra TLS intermediate certificates'
  url: https://tailscale.com/security-bulletins
  published_utc: '2026-10-21'
  scope_note: Vendor recommends Tailscale 1.104.2 or later on devices whose OS trusts the compromised TLS intermediates. Assess the installed App Store build and macOS trust store; WireGuard peer traffic is outside this public-Web-PKI issue.
---

# Tailscale

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Tailscale%20macOS%20App%20Store). Historical Tailscale application CPEs exist, but no CPE was verified as an exact mapping to the macOS App Store Network Extension variant. General client, Android, standalone macOS, operator, and server issues are not automatically assigned to this package.

## Application brief

[Tailscale](https://tailscale.com/) joins devices to a private mesh network called a tailnet. The macOS [App Store variant](https://tailscale.com/docs/concepts/macos-variants) is a sandboxed GUI using a Network Extension. It coordinates device identity and network maps through the control plane and can connect peers directly or through DERP relays. Tailnet policy, device approval, identity provider, exit-node settings, and optional SSH or Serve features determine actual access. App Store ID **1475387142** is distinct from Tailscale's standalone macOS package and its `tailscaled` CLI-only configuration.

## Endpoint footprint

[Tailscale's daemon guide](https://tailscale.com/docs/reference/tailscaled) names the App Store GUI process `Tailscale` and its network daemon `IPNExtension`; it expressly distinguishes these from standalone `io.tailscale.ipn.macsys.network-extension` and CLI-only `tailscaled`. A [public macOS observation](https://github.com/tailscale/tailscale/issues/6135) shows `/Applications/Tailscale.app/Contents/MacOS/Tailscale` with the App Store bundle identity. [Tailscale MDM guidance](https://tailscale.com/docs/integrations/mdm/mac) identifies bundle `io.tailscale.ipn.macos` and Team ID `W5364U7YZB`. [Uninstall guidance](https://tailscale.com/docs/features/client/uninstall) lists the corresponding per-user `~/Library/.../io.tailscale.ipn.macos` data locations; they are state artifacts, not executable selectors.

## Operating system support

This profile targets the **macOS App Store** package. Tailscale also supports Windows, Linux, mobile, and other platforms, but their daemon names, package paths, and security boundaries should not be inferred from this macOS bundle.

## Network telemetry

The [firewall guidance](https://tailscale.com/docs/reference/faq/firewall-ports) identifies `controlplane.tailscale.com` for control-plane and DERP-map material, while peer and relay destinations change. The domain is a **shared service lead**, not a unique App Store presence signal. Correlate it with `Tailscale`/`IPNExtension`, bundle ID, authenticated tailnet, WireGuard interface, policy events, and peer or relay connections. Domain-only matches can reflect a browser or another Tailscale client.

## Signing certificates

Tailscale's [MDM profile](https://tailscale.com/docs/integrations/mdm/mac) allows Team ID **W5364U7YZB**, associated with Tailscale's macOS extension. The vendor identity is **Tailscale Inc.**, but the documentation is not a measured signer subject. No current leaf certificate subject, serial, expiry, or SHA-256 fingerprint is asserted. Verify `codesign` on the installed app and its extension before policy use.

## Company and iconography

Tailscale was founded in **2019** in **Canada**, according to [company background](https://ca.linkedin.com/company/tailscale) and [Canadian company research](https://canadatechintelligence.ca/companies/tailscale) (third party). Its [official download page](https://tailscale.com/download/mac) and [Mac App Store listing](https://apps.apple.com/us/app/tailscale/id1475387142) provide current product branding and iconography; imagery is referenced, not copied. Confirm the contracting Tailscale entity and data-processing terms for the tenant.

## Analyst notes

Correlate App Store ID, `_MASReceipt`, bundle `io.tailscale.ipn.macos`, Team ID, `Tailscale` and `IPNExtension`, version, and device enrollment. A `tailscaled` process alone generally indicates a different macOS distribution model. Avoid interpreting a control-plane hostname as proof that a particular peer session or data transfer occurred.

## TPRM intake considerations

**Potential risk.** Tailnet membership can create paths into internal systems; policy mistakes, unmanaged devices, reusable auth keys, or broad exit-node routes can enlarge access. Control-plane metadata includes device and identity information, while the data plane may traverse direct peers or relays.

**Questions and evidence to request.**

- Document tailnet owner, identity provider, MFA, device approval, key expiry, posture checks, grants/ACLs, and who may enable exit nodes, subnet routers, SSH, Serve, or Funnel.
- Review control-plane data types, residency, retention, access, subprocessors, incident terms, and administrative/audit log export.
- Verify App Store deployment policy, Network Extension approval, Team ID and signature checks, client update SLA, and whether the October 2026 TLS-intermediate advisory affects the installed build and macOS trust store.
- Test device revocation, lost-device response, auth-key rotation, offboarding, and removal of local tailnet state.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T02:49:19Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [TS-2026-013: Leaked eMudhra TLS intermediate certificates](https://tailscale.com/security-bulletins) — Tailscale, 2026-10-21 (First party). The vendor recommends client version 1.104.2 or later on systems that still trust the compromised intermediates. Standard WireGuard peer traffic is not affected by this public-Web-PKI issue. The separate October Tailscale SSH server findings do not apply to this App Store GUI package, which cannot host Tailscale SSH.

## Sources

- [Mac App Store and standalone variant differences](https://tailscale.com/docs/concepts/macos-variants) (First party)
- [macOS MDM bundle and Team ID](https://tailscale.com/docs/integrations/mdm/mac) (First party)
- [Process architecture](https://tailscale.com/docs/reference/tailscaled) (First party)
- [Observed macOS executable path](https://github.com/tailscale/tailscale/issues/6135) (Third party)
- [Control-plane and relay networking](https://tailscale.com/docs/reference/faq/firewall-ports) (First party)
- [Tailscale security bulletins](https://tailscale.com/security-bulletins) (First party)
