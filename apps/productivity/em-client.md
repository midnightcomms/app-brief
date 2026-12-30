---
title: eM Client
slug: em-client
category: productivity
summary: Desktop email and calendar client for multiple mail accounts; this brief's process detector covers the vendor-documented Windows 11 MSIX package.
vendor: eM Client s.r.o.
website: https://www.emclient.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:50:32Z'
supported_os:
- name: Windows
  scope: Vendor-documented eM Client 11 MSIX package and its MailClient.exe process; the ranked older Microsoft Store item 9NM8S4PVF0N2 currently lists a different package publisher suffix and has not had its executable inventoried.
  source: https://www.emclient.com/msix-deployment
  source_party: first-party
- name: macOS
  scope: eM Client offers a separate Mac desktop build, but this review has not established its executable path or process selector.
  source: https://www.emclient.com/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: MailClient.exe
    role: Main eM Client 11 MSIX process; distinct from the emclient.exe application execution alias
    source: https://www.emclient.com/msix-deployment
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\eMClient.20054CA46072C_
    role: Version-independent vendor-documented MSIX package prefix; inspect the publisher suffix and deployed version
    source: https://www.emclient.com/msix-deployment
    source_party: first-party
  - value: C:\Program Files (x86)\eM Client\
    role: Legacy MSI directory for eM Client 10; context only because this brief's detector targets MSIX
    source: https://www.emclient.com/msix-deployment
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# eM Client

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=eM%20Client&keywordExactMatch). NVD lists historical emclient:emclient and emclient:em_client CPE families, but the live exact-phrase search found no version 11 MSIX mapping. Do not apply legacy CPE versions to the current vendor MSIX.

## Application brief

[eM Client](https://www.emclient.com/) is a desktop mail, calendar, contacts, and task client that can connect to multiple personal or organizational accounts. It handles downloaded messages and attachments locally and can synchronize with provider services according to each configured account. The vendor's [deployment guide](https://www.emclient.com/msix-deployment) describes a packaging change from the older version 10 MSI to a version 11 MSIX with native x86, x64, and ARM64 builds. The ranked [Microsoft Store item 9NM8S4PVF0N2](https://www.microsoft.com/en-gb/p/em-client/9nm8s4pvf0n2) currently lists package family `eMClient.20054CA46072C_rq410mg92b554` and version 10.4 in [Microsoft catalog metadata](https://displaycatalog.mp.microsoft.com/v7.0/products/9NM8S4PVF0N2?market=GB&languages=en-US). The vendor's version 11 MSIX has a different publisher suffix, `veq4nz3ze5v72`, and is not assumed to be the same Store package.

## Endpoint footprint

The [vendor's MSIX deployment guide](https://www.emclient.com/msix-deployment) names `C:\Program Files\WindowsApps\eMClient.20054CA46072C_<version>_<arch>__veq4nz3ze5v72` as the version 11 install directory and `MailClient.exe` as the real application binary. It describes `emclient.exe` as an execution alias for scripts; an alias invocation is not the installed image name. A [user report in the vendor forum](https://forum.emclient.com/t/mydockfinder-em-client-11-msix-mapped-network-drives-vs-window-grouping/120621) independently records a full version 11 WindowsApps path ending in `MailClient.exe`. The generated process search guards that image with the MSIX family prefix, then requires local confirmation of the publisher suffix, version, and signature.

The vendor also documents the older `C:\Program Files (x86)\eM Client` MSI path, which remains context only here. The ranked Store version 10 package shares the identity-name prefix but has a distinct publisher suffix. Its process list was not reviewed, so the chart record must stay in progress until a Store-specific installed image is verified. The vendor advertises a Mac client; its executable is outside this brief's reviewed endpoint inventory.

## Network telemetry

Mail, calendar, and contact synchronization can contact user-configured provider hosts over different protocols, so a global eM Client domain allowlist would misattribute account traffic. The [vendor deployment guide](https://www.emclient.com/msix-deployment) documents `licensing.emclient.com` and `cdn-dist.emclient.com` as deployment or update infrastructure for its direct MSIX channel; neither hostname alone proves the client is installed, and neither is promoted as a domain detector. Correlate account configuration, signed image path, local mail database access, and provider-side sign-in events.

## Signing certificates

The [vendor says](https://www.emclient.com/msix-deployment) its version 11 MSIX package is signed by **eM Client s.r.o.** and shows a package publisher distinguished name with that organization and `C=CZ`. No current leaf certificate fingerprint, serial, or validity dates were reviewed. The ranked Store item's publisher suffix differs from the vendor's direct MSIX, so do not transfer a signer claim between them without checking an installed package.

## Company and iconography

The product is published by **eM Client s.r.o.**, as stated in the vendor's [MSIX package documentation](https://www.emclient.com/msix-deployment). The official site and Store listing use the eM Client blue envelope mark. The mark is a navigation aid, not an authenticity test; confirm the package publisher, file signature, and configured mail provider. The catalog's publisher review links the founding and country claims separately from product launch dates.

## Analyst notes

The same device may contain remnants of an older MSI after the MSIX migration, including mail data and settings. A `MailClient.exe` hit under the reviewed package family is a presence lead only. Validate the version, publisher suffix, account ownership, and whether stored messages or attachments fall under retention policy. The Store version 10 chart identity remains a separate research task.

## TPRM intake considerations

**Potential risk.** This client can store and display organizational mail, contacts, calendar content, and attachments. Account tokens, local databases, plugins, and automatic update channels affect confidentiality and persistence after staff departure.

**Questions and evidence to request.** Identify approved mail providers and protocols, delegated account scopes, SSO/MFA behavior, local encryption and backup policy, attachment handling, plugin permissions, retention and discovery requirements, telemetry export, patch ownership, signature validation, deployment channel, incident notices, and account and local-data removal procedures.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:46:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research story in the past six months was verified for this exact eM Client 11 package. Vendor forum migration reports establish packaging behavior, not a security incident.

## Sources

- [eM Client vendor MSIX deployment guide](https://www.emclient.com/msix-deployment) (First party; package, process, path, signer name, and update channel)
- [Vendor forum installed-image report](https://forum.emclient.com/t/mydockfinder-em-client-11-msix-mapped-network-drives-vs-window-grouping/120621) (Third party; independent endpoint path observation)
- [Microsoft Store catalog item 9NM8S4PVF0N2](https://displaycatalog.mp.microsoft.com/v7.0/products/9NM8S4PVF0N2?market=GB&languages=en-US) (Third party; older Store package identity only)
