---
title: VPN Unlimited
slug: vpn-unlimited
category: vpn
summary: KeepSolid VPN client that tunnels endpoint traffic through selectable regions and supports multiple protocols.
vendor: KeepSolid Inc.
website: https://www.vpnunlimited.com/
updated: '2026-12-30'
updated_utc: '2026-12-30T00:01:40Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9NRQBLR605RG and separate vendor standalone installer; the active process/path evidence is for the conventional installer, not a measured Store package.
  source: https://www.vpnunlimited.com/help/manuals/vpn-store-version-on-windows
  source_party: first-party
- name: macOS
  scope: KeepSolid advertises a separate Mac client; its executable and bundle path were not reviewed for this card.
  source: https://www.vpnunlimited.com/
  source_party: first-party
- name: Linux
  scope: KeepSolid advertises a separate Linux client; its process and path were not reviewed for this card.
  source: https://www.vpnunlimited.com/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: vpn-unlimited.exe
    role: Main Windows standalone installer executable named by vendor and third-party installer inventory.
    source: https://www.vpnunlimited.com/help/manuals/windows-10
    source_party: first-party
  - value: open-vpn.exe
    role: VPN helper named by vendor for Windows firewall prompts; context only until its specific installed path and package channel are measured.
    source: https://www.vpnunlimited.com/help/manuals/windows-10
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\VPN Unlimited\
    role: Conventional all-users Windows installation root reported for VPN Unlimited 9.0.5; not the Store package path.
    source: https://www.advanceduninstaller.com/VPN-Unlimited-9_0_5-a15a7e15822f9e23832d2ac3357c4ee5-application.htm
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes: []
    paths: []
  macOS:
    processes: []
    paths: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9NRQBLR605RG
  name: VPN Unlimited®
  identity_source: https://www.microsoft.com/en-us/p/vpn-unlimited/9nrqblr605rg
  corroboration_source: https://www.vpnunlimited.com/help/manuals/vpn-store-version-on-windows
  scope_note: The exact Windows Store product is VPN Unlimited by KeepSolid Inc., package family 89E2DF08.VPNUnlimited-SecurePrivateInternetConnect_6bkczb78q4msy. KeepSolid documents a Store edition separately from its standalone installer. The sourced vpn-unlimited.exe process and Program Files (x86) root belong to the conventional installer; the Store package executable/path was not independently measured. Confirm distribution, package, version, and signature before Store-specific attribution.
---

# VPN Unlimited

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VPN%20Unlimited). NVD's only matching CPE is for historical VPN Unlimited 4.2.0 on macOS, so it is not mapped to the current Windows Store or standalone build. Older Windows CVE-2020-37101 is outside the six-month window and requires its own version check.

## Application brief

[VPN Unlimited](https://www.vpnunlimited.com/) is KeepSolid's consumer VPN client. It routes selected endpoint traffic through an encrypted tunnel to a chosen server region and offers account controls, protocol selection, startup behavior, a kill switch, and optional server or device-slot purchases. KeepSolid publishes a [separate Microsoft Store usage manual](https://www.vpnunlimited.com/help/manuals/vpn-store-version-on-windows) and [standalone Windows client guidance](https://www.vpnunlimited.com/help/manuals/how-to-use-on-windows). The [current Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NRQBLR605RG?market=US&languages=en-US) identifies Store item `9NRQBLR605RG`, publisher KeepSolid Inc., and package family `89E2DF08.VPNUnlimited-SecurePrivateInternetConnect_6bkczb78q4msy`. Those distribution channels must remain distinct in endpoint attribution.

## Operating system support

KeepSolid advertises **Windows, macOS, and Linux** desktop clients on its [product site](https://www.vpnunlimited.com/). The ranked chart identity and the active endpoint selector here cover Windows only. The separate Mac and Linux process names, installed paths, and signing states are research gaps; a cross-platform product claim does not establish a local selector on either OS.

## Endpoint footprint

KeepSolid's [Windows installation manual](https://www.vpnunlimited.com/help/manuals/windows-10) identifies `vpn-unlimited.exe` and `open-vpn.exe` as files that may request firewall access. A [third-party inventory of conventional Windows version 9.0.5](https://www.advanceduninstaller.com/VPN-Unlimited-9_0_5-a15a7e15822f9e23832d2ac3357c4ee5-application.htm) records `vpn-unlimited.exe` as the main executable under `C:\Program Files (x86)\VPN Unlimited\`. The active process hunt combines the main image name with that conventional installation root; the helper is listed for review but not actively detected. The current Store MSIX executable and path were not measured. Look for the exact Store family in package inventory before calling a conventional path hit a Store installation.

The supported macOS and Linux clients are separate distributions. Their process names, executable images, and installation paths remain research gaps in this review; no Mac or Linux endpoint selector is active here.

## Network telemetry

The service's [Windows manual](https://www.vpnunlimited.com/help/manuals/how-to-use-on-windows) describes protocol choice, server selection, startup, and support-log submission. Destination IPs and hostnames can change by region and protocol, and shared VPN infrastructure cannot establish which app generated a connection. No static Windows-client-exclusive domain, port, or TLS identity was verified for detection. Correlate tunnel adapter, guarded process, account, selected region, and external destination to assess use.

## Signing certificates

The Store catalog names **KeepSolid Inc.** as publisher. A [third-party historical download record](https://download.org/windows/vpn-unlimited) reports a KeepSolid Inc. signature for a 9.6.0 EXE installer, but it does not establish the installed `vpn-unlimited.exe` PE signer or current Store package leaf certificate. No verified serial or fingerprint is available; collect local Authenticode and package signature before enabling signer-only queries.

## Company and iconography

[KeepSolid's history](https://www.keepsolid.com/history) dates the company to **2013**, and a [third-party corporate review](https://www.top10vpn.com/reviews/vpn-unlimited/?tab=key_data) traces its predecessor Simplex Solutions to **Odessa, Ukraine**. [KeepSolid's current contact page](https://www.keepsolid.com/contacts/) lists a **New York, United States** address for KeepSolid Inc.; origin and current legal domicile are separate facts. The service launched on iOS in November 2013 per its [product history](https://www.vpnunlimited.com/about), then expanded to desktop platforms. Its shield/lock branding identifies the product visually but cannot authenticate a binary.

## Analyst notes

A VPN client can alter routing, DNS behavior, and visibility of downstream destinations. Determine whether it is an approved privacy tool, a user-installed bypass of enterprise egress controls, or a legitimate test installation. The detector covers one conventional Windows footprint and will miss Store and other installer layouts until those are measured. A Store inventory record establishes installation, while guarded process and adapter telemetry establish execution.

## TPRM intake considerations

**Potential risk.** The VPN provider may handle account identifiers, billing, source IPs, support logs, and exit-node traffic. Tunnel operation can bypass enterprise monitoring or conflict with corporate VPN and DNS controls. Policies and data retention should be assessed against actual protocol and server-region choices.

**Questions and evidence to request.** Confirm legal contracting entity, data jurisdiction, traffic and connection-log policy, independent audit scope, encryption and protocol settings, key custody, server ownership, subprocessors, breach notice, support-log contents, incident response, update channel, package signer, and administrative controls for allowed regions and split tunneling.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-30 through 2026-12-30 UTC; checked 2026-12-30T00:01:40Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware story was verified as specific to the current Windows VPN Unlimited client. The historical Mac CPE and old Windows issue must not be attributed to the ranked Store package without version and channel evidence.

## Sources

- [VPN Unlimited product and OS overview](https://www.vpnunlimited.com/) (First party; service purpose and desktop OS support; GET reviewed 2026-12-30 UTC)
- [KeepSolid Microsoft Store edition manual](https://www.vpnunlimited.com/help/manuals/vpn-store-version-on-windows) (First party; separate Store edition and features; GET reviewed 2026-12-30 UTC)
- [KeepSolid standalone Windows manual](https://www.vpnunlimited.com/help/manuals/windows-10) (First party; Windows process names and firewall context; GET reviewed 2026-12-30 UTC)
- [Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NRQBLR605RG?market=US&languages=en-US) (Third-party platform; Store identity, publisher and package family; GET reviewed 2026-12-30 UTC)
- [Conventional installer version 9.0.5 inventory](https://www.advanceduninstaller.com/VPN-Unlimited-9_0_5-a15a7e15822f9e23832d2ac3357c4ee5-application.htm) (Third party; main executable and installation root; GET reviewed 2026-12-30 UTC)
- [Historical signed EXE installer](https://download.org/windows/vpn-unlimited) (Third party; older installer signer name only; GET reviewed 2026-12-30 UTC)
- [KeepSolid corporate history](https://www.keepsolid.com/history) (First party; 2013 founding; GET reviewed 2026-12-30 UTC)
- [KeepSolid current contact](https://www.keepsolid.com/contacts/) (First party; current New York address; GET reviewed 2026-12-30 UTC)
- [Third-party origin review](https://www.top10vpn.com/reviews/vpn-unlimited/?tab=key_data) (Third party; predecessor's Ukraine origin; GET reviewed 2026-12-30 UTC)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VPN%20Unlimited) (Third party; historical Mac-only CPE; GET reviewed 2026-12-30 UTC)
- [NVD CVE keyword search](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=VPN%20Unlimited) (Third party; older records only; GET reviewed 2026-12-30 UTC)
