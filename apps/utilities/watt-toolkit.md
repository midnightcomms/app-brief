---
title: Watt Toolkit
slug: watt-toolkit
category: utilities
summary: Cross-platform Steam utility for account switching, local network acceleration, inventory management, and authentication tokens.
vendor: Beyond Dimension
website: https://steampp.net/
updated: '2026-12-22'
updated_utc: '2026-12-22T20:15:36Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product 9MTCFHS560NG maps to package family 4651ED44255E.47979655102CE_k6txddmbb6c52; direct releases are a separate channel.
  source: https://github.com/BeyondDimension/SteamTools/blob/develop/README.en.md
  source_party: first-party
- name: macOS
  scope: Vendor-supported desktop release; the Mac executable and installed bundle for the ranked Windows Store product are outside this card's verified footprint.
  source: https://github.com/BeyondDimension/SteamTools/blob/develop/README.en.md
  source_party: first-party
- name: Linux
  scope: Vendor-supported desktop release and AUR channels; no Linux process or package path is attributed to this Windows Store product.
  source: https://github.com/BeyondDimension/SteamTools/blob/develop/README.en.md
  source_party: first-party
indicators:
  binaries:
  - value: Steam++.exe
    role: Main executable observed in the Watt Toolkit Microsoft Store Appx package; pair with package image path.
    source: https://github.com/BeyondDimension/SteamTools/issues/4168
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\4651ED44255E.47979655102CE_
    role: Version-independent prefix for the exact Appx package InstallLocation observed with Steam++.exe.
    source: https://github.com/BeyondDimension/SteamTools/issues/4168
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Watt Toolkit

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Watt%20Toolkit). No exact NVD CPE was established for Watt Toolkit Store product 9MTCFHS560NG; similarly named Steam utilities and unrelated SteamTools projects are excluded.

## Application brief

[Watt Toolkit](https://github.com/BeyondDimension/SteamTools/blob/develop/README.en.md), formerly Steam++, is an open-source utility for Steam account switching, local network acceleration, inventory management, game tools, and locally held authentication tokens. The vendor's distribution list links Microsoft Store product **9MTCFHS560NG** as well as direct release and Linux channels. Those channels can have different installation paths and signing chains. Several features operate on Steam state or network settings, so an inventory finding warrants a deployment-role check.

## Operating system support

The [vendor's platform matrix](https://github.com/BeyondDimension/SteamTools/blob/develop/README.en.md) lists Windows, macOS, and Linux features. The reviewed endpoint selector below covers the **Windows Microsoft Store package** only. Mac and Linux installations need their own product-scoped executable, path, and signer review before platform-specific detections can be generated.

## Endpoint footprint

The [Microsoft catalog record for Store item 9MTCFHS560NG](https://displaycatalog.mp.microsoft.com/v7.0/products/9MTCFHS560NG?market=US&languages=en-US), reviewed 2026-12-22 UTC, maps the item to package family `4651ED44255E.47979655102CE_k6txddmbb6c52`. A separate [product issue with an Appx version check](https://github.com/BeyondDimension/SteamTools/issues/4168) identifies package `4651ED44255E.47979655102CE`, obtains its `InstallLocation`, and inspects `Steam++.exe` inside that location. It reports package version 3.2.1.0 and product version 3.2.0. The observed package name matches the catalog family. The generated presence hunt combines `Steam++.exe` with the version-independent `C:\Program Files\WindowsApps\4651ED44255E.47979655102CE_` image-path prefix. Verify the full installed package family, file signature, and hash; a portable `Steam++.exe` elsewhere is not an exact Store-package match.

macOS and Linux are vendor-supported, but this review did not establish package-specific process names or executable paths for those releases. They remain research gaps and have no Mac or Linux detection filter in this brief.

## Network telemetry

The vendor describes a local acceleration feature based on reverse proxy behavior and account features tied to gaming platforms. No stable vendor-only remote host set was verified for the Store package. Process-linked connections may reflect Steam, Epic, or other user-selected services rather than a Watt Toolkit control plane. Correlate network events with the guarded process image path, local proxy/listener state, user configuration, and approved account use.

## Signing certificates

The Store lists publisher **软妹币玩家**. The [Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9MTCFHS560NG?market=US&languages=en-US) reports Appx package publisher identity `CN=A90E406B-B2D3-4A23-B061-0FA1D65C4F66`; this is not a verified leaf certificate subject or thumbprint for `Steam++.exe`. Check the current executable signature on the endpoint before signer-based policy or attribution.

## Company and iconography

The [project repository](https://github.com/BeyondDimension/SteamTools) identifies Beyond Dimension as the maintainer and uses a toolbox identity for Watt Toolkit. The [maintainer's GitHub organization](https://github.com/BeyondDimension) identifies 长沙次元超越科技有限公司 and locates it in **China**. The Microsoft Store lists **软妹币玩家** as the publisher of this specific package; the precise legal relationship between that Store account and the company needs contract review. The company's founding year was not established. Review the current icon on the [official Store listing](https://apps.microsoft.com/store/detail/watt-toolkit/9MTCFHS560NG) and verify package publisher independently during intake.

## Analyst notes

The package can legitimately change local proxy behavior and interact with Steam accounts. A process hit shows execution, not which feature ran or whether a game account was accessed. Record the Store ID, Appx package family, executable hash, signer, version, and deployment approval before escalating.

## TPRM intake considerations

**Potential risk.** Account switching and local token storage can put gaming credentials on a managed endpoint. Network acceleration may change proxy, hosts, or certificate trust behavior depending on feature and version. These functions can affect monitoring and access controls even if the binary is legitimate.

**Questions and evidence to request.** Confirm the approved use case, Store versus direct-release channel, update and signing process, token protection and recovery, local proxy/hosts behavior, certificate handling, logging, endpoint support ownership, incident reporting, and data removal on offboarding. Test policy interaction with the exact version and configuration selected for deployment.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-15 through 2026-12-15 UTC; checked 2026-12-15T20:06:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security research story was verified as specifically assessing this Watt Toolkit Store package. Product issue reports are technical context, not evidence of compromise.

## Sources

- [Official Watt Toolkit project and Store link](https://github.com/BeyondDimension/SteamTools/blob/develop/README.en.md) (First party; product, channels, operating systems)
- [Microsoft catalog package record for 9MTCFHS560NG](https://displaycatalog.mp.microsoft.com/v7.0/products/9MTCFHS560NG?market=US&languages=en-US) (Third-party platform record; exact Store ID, package family, package publisher identity; reviewed 2026-12-22 UTC)
- [Beyond Dimension company profile](https://github.com/BeyondDimension) (First party; organization name and country)
- [Store-package executable and Appx identity observation](https://github.com/BeyondDimension/SteamTools/issues/4168) (Third party; Windows process and package scope)
- [Microsoft Store Watt Toolkit](https://apps.microsoft.com/store/detail/watt-toolkit/9MTCFHS560NG) (Third party; Store publisher and iconography)
- [Third-party Store package catalog](https://dbox.tools/store/products/9MTCFHS560NG/) (Third party; package publisher identity)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Watt%20Toolkit) (Third party; CPE review)
