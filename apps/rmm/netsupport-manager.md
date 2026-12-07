---
title: NetSupport Manager
slug: netsupport-manager
category: rmm
summary: On-premises remote-control suite with a Windows client, technician console and optional
  Gateway.
vendor: NetSupport Ltd
website: https://www.netsupportmanager.com/complete-remote-control/
supported_os:
- name: Windows
  scope: Vendor setup guide documents Windows client and Control components.
  source: https://resources.netsupportsoftware.com/resources/getting-started/NetSupport-Manager-Getting-Started-Guide.pdf
  source_party: first-party
- name: macOS
  scope: Vendor upgrade guide documents a macOS Manager PKG; this review did not verify installed
    image paths.
  source: https://kb.netsupportsoftware.com/knowledge-base/recommended-procedure-for-upgrading-netsupport-manager-to-the-latest-version/
  source_party: first-party
- name: Linux
  scope: Vendor KB documents a NetSupport Manager Linux Client under /usr/nsm; current package availability
    was not verified.
  source: https://kb.netsupportsoftware.com/knowledge-base/running-the-support-tool-for-netsupport-manager-linux-clients/
  source_party: first-party
indicators:
  binaries:
  - value: client32.exe
    role: NetSupport Manager Windows Client process shown in vendor manual.
    source: https://resources.netsupportsoftware.com/resources/manualpdfs/nsm_manual_mac_uk.pdf
    source_party: first-party
  paths:
  - value: C:\Program Files (x86)\NetSupport\NetSupport Manager\
    role: Default 64-bit Windows installation directory; guard to distinguish NetSupport School.
    source: https://resources.netsupportsoftware.com/resources/getting-started/NetSupport-Manager-Getting-Started-Guide.pdf
    source_party: first-party
  - value: C:\Program Files (x86)\NetSupport\NetSupport Manager\Deploy\Client32u.ini
    role: Client configuration deployment template; context only.
    source: https://kb.netsupportsoftware.com/knowledge-base/recommended-procedure-for-upgrading-netsupport-manager-to-the-latest-version/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes: []
    paths:
    - value: /usr/nsm
      role: Vendor-documented Linux Client installation directory; no exact executable was verified.
      source: https://kb.netsupportsoftware.com/knowledge-base/running-the-support-tool-for-netsupport-manager-linux-clients/
      source_party: first-party
      detect: false
recent_research:
- title: ClearFake WebDAV infection chain delivers Amatera stealer, ZigCryptoStealer, and NetSupport
    Manager
  url: https://blog.talosintelligence.com/clearfake-webdav-infection-chain/
  published_utc: '2026-09-08'
  scope_note: Cisco Talos documents a campaign using a renamed NetSupport client; campaign delivery
    is separate from authorized product use.
- title: Are threat actors using AI? A fake YouTuber, 1,660 bot comments and a NetSupport RAT
  url: https://blueteam.cool/posts/quantai-fake-youtube-netsupport-rat/
  published_utc: '2026-11-11'
  scope_note: Independent researcher observed signed NetSupport Manager client deployed through a
    ClickFix lure; gateway domains are campaign-specific.
updated: '2026-12-07'
updated_utc: '2026-12-07T13:05:28Z'
---

# NetSupport Manager

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NetSupport+Manager). No exact current NetSupport Manager product CPE was established in the NVD Dictionary keyword review.

## Application brief

[NetSupport Manager](https://www.netsupportmanager.com/complete-remote-control/) is a commercial on-premises remote-control suite. Organizations install a Client on managed hosts, a Control console for technicians and optionally a Gateway for wider network access. The vendor documents remote command prompt, process/service control, inventory and session recording; [LOLRMM](https://lolrmm.io/tools/netsupport-manager/) tracks frequent abuse of the legitimate software.

## Endpoint footprint

The [vendor manual](https://resources.netsupportsoftware.com/resources/manualpdfs/nsm_manual_mac_uk.pdf) shows `client32.exe` as the Windows Client process. The [getting-started guide](https://resources.netsupportsoftware.com/resources/getting-started/NetSupport-Manager-Getting-Started-Guide.pdf) shows the default `C:\Program Files (x86)\NetSupport\NetSupport Manager\` installation root on 64-bit systems, and the [upgrade KB](https://kb.netsupportsoftware.com/knowledge-base/recommended-procedure-for-upgrading-netsupport-manager-to-the-latest-version/) describes `Client32u.ini` in deployment packages. The process hunt guards `client32.exe` with the Manager root to reduce collisions with NetSupport School and renamed campaign copies. The vendor offers a macOS PKG, but the installed macOS process/path were not verified, so no Mac path hunt is generated. A [vendor Linux Client KB](https://kb.netsupportsoftware.com/knowledge-base/running-the-support-tool-for-netsupport-manager-linux-clients/) documents `/usr/nsm` as a Linux installation directory, but the reviewed article is older and does not establish a current executable path, so `/usr/nsm` remains context only.

## Operating system support

**Windows**, **macOS**, **Linux**. Deployment type and installer options may change paths.

## Network telemetry

[NetSupport Manager](https://www.netsupportmanager.com/complete-remote-control/) can operate on LAN, WAN or through an organization-hosted Gateway. There is no universal client destination; `netsupportmanager.com` is a product website and campaign domains are attacker-specific. Correlate client egress with authorized Gateway addresses and remote-session records.

## Signing certificates

Legitimate NetSupport Manager client builds can be signed by **NetSupport Ltd**; [LOLRMM](https://lolrmm.io/tools/netsupport-manager/) records that signer name and separate bundled third-party signing identities. A renamed signed client remains a remote-access tool; verify signer, file version, path and tenant configuration together.

## Company and iconography

The [UK Companies House record](https://company-information.service.gov.uk/company/02386638) shows NetSupport Ltd. was incorporated on **18 May 1989** and registered in the **United Kingdom**; it previously used the name Productive Computer Insight Limited. The [vendor site](https://www.netsupportmanager.com/) supplies official product iconography and current commercial positioning.

## Analyst notes

Differentiate authorized NetSupport support deployments from hidden or renamed NetSupport RAT activity. The default Manager path hunt excludes renamed samples intentionally; investigate signed or unsigned `client32.exe` copies outside approved directories and correlate initial execution with downloaded archives, Startup items or script loaders. A similarly named NetSupport School install has a separate product directory.

## TPRM intake considerations

Ask who owns the on-premises Gateway, exposure to the internet, technician MFA and AD integration, client consent mode, file/command permissions, encryption configuration, session recording, licence control, client updates and removal. Verify whether support infrastructure and logs remain under the customer or an MSP.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:03:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [ClearFake WebDAV infection chain delivers Amatera stealer, ZigCryptoStealer, and NetSupport Manager](https://blog.talosintelligence.com/clearfake-webdav-infection-chain/) — Cisco Talos reports a September 2026 campaign using a renamed NetSupport client. The delivery chain and filename are campaign-specific.
- [Are threat actors using AI? A fake YouTuber, 1,660 bot comments and a NetSupport RAT](https://blueteam.cool/posts/quantai-fake-youtube-netsupport-rat/) — November 2026 research observed a legitimate signed client installed by a ClickFix lure; its gateway domain is not a vendor endpoint.

## Credits and sources

- [UK Companies House](https://company-information.service.gov.uk/company/02386638) (Third party; legal entity and incorporation)
- [Vendor Linux Client KB](https://kb.netsupportsoftware.com/knowledge-base/running-the-support-tool-for-netsupport-manager-linux-clients/) (First party; Linux installation directory)
- [Cisco Talos ClearFake research](https://blog.talosintelligence.com/clearfake-webdav-infection-chain/) (Third party; 2026 abuse case)
- [BlueTeamCoolTeam NetSupport research](https://blueteam.cool/posts/quantai-fake-youtube-netsupport-rat/) (Third party; 2026 abuse case)
- [https://www.netsupportmanager.com/complete-remote-control/](https://www.netsupportmanager.com/complete-remote-control/) (First party; product capabilities and network model)
- [https://resources.netsupportsoftware.com/resources/manualpdfs/nsm_manual_mac_uk.pdf](https://resources.netsupportsoftware.com/resources/manualpdfs/nsm_manual_mac_uk.pdf) (First party; client32.exe process)
- [https://resources.netsupportsoftware.com/resources/getting-started/NetSupport-Manager-Getting-Started-Guide.pdf](https://resources.netsupportsoftware.com/resources/getting-started/NetSupport-Manager-Getting-Started-Guide.pdf) (First party; default Windows install directory)
- [https://kb.netsupportsoftware.com/knowledge-base/recommended-procedure-for-upgrading-netsupport-manager-to-the-latest-version/](https://kb.netsupportsoftware.com/knowledge-base/recommended-procedure-for-upgrading-netsupport-manager-to-the-latest-version/) (First party; macOS package and client config)
- [https://lolrmm.io/tools/netsupport-manager/](https://lolrmm.io/tools/netsupport-manager/) (Third party; abuse/signer context)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM credit)
