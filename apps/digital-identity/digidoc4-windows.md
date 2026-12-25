---
title: DigiDoc4
slug: digidoc4-windows
category: digital-identity
summary: RIA desktop client for Estonian digital signatures, document encryption, and ID-card management.
vendor: Riigi Infosüsteemi Amet
website: https://www.id.ee/en/
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
chart_aliases:
- source_type: windows
  source_id: 9PFPFK4DJ1S6
  name: DigiDoc4
  identity_source: https://www.microsoft.com/et-ee/p/digidoc4/9pfpfk4dj1s6
  corroboration_source: https://www.id.ee/en/id-software/id-software-computers/installing-digidoc4-application
  scope_note: RIA identifies this Microsoft Store ID as DigiDoc4; the Windows MSI and Store routes are separate
    distribution methods.
- source_type: macos
  source_id: '1370791134'
  name: DigiDoc4
  identity_source: https://apps.apple.com/cy/app/digidoc4/id1370791134
  corroboration_source: https://www.id.ee/en/developer-and-administrator/developers/id-software-architecture
  scope_note: Apple lists this exact Mac App Store ID as DigiDoc4 by RIA at version 4.11.2; RIA identifies the
    Mac App Store qdigidoc4.app as its desktop client. The observed executable path is version 4.9.1 scoped.
supported_os:
- name: Windows
  scope: Current Store or MSI client; supported Windows 10 x64, Windows 11, Server 2019/2022/2025.
  source: https://www.id.ee/en/id-software/id-software-computers/supported-operating-systems
  source_party: first-party
- name: macOS
  scope: RIA DigiDoc4 Mac App Store distribution 1370791134 for macOS 14 or later; separate from Windows Store ID.
  source: https://www.id.ee/en/id-software/id-software-computers/supported-operating-systems
  source_party: first-party
- name: Linux
  scope: Ubuntu desktop ID software is distributed separately; exact installed process and path were not verified
    for this Windows chart profile.
  source: https://id.ee/en/id-software/id-software-computers/installing-digidoc4-application
  source_party: first-party
indicators:
  binaries:
  - value: qdigidoc4.exe
    role: Main Windows DigiDoc4 executable, listed for current ID software 26.11
    source: https://www.id.ee/en/developer-and-administrator/developers/id-software-architecture
    source_party: first-party
  paths:
  - value: C:\Program Files\DigiDoc4 Client\
    role: MSI installation directory inferred from DigiDoc4 4.11.1 installer Directory table; not a Store package
      path
    source: https://addremoveprograms.com/application/digidoc4/
    source_party: third-party
  domains:
  - value: id.eesti.ee
    role: Central configuration and update lookup; shared ID software destination
    source: https://www.id.ee/en/article/list-of-urls-contacted-internally-by-the-id-card-software/
    source_party: first-party
  - value: eid-dd.ria.ee
    role: DigiDoc4 timestamp, Mobile-ID, and Smart-ID service host; shared service
    source: https://www.id.ee/en/article/list-of-urls-contacted-internally-by-the-id-card-software/
    source_party: first-party
  - value: siva.eesti.ee
    role: Signature-validation service; shared service
    source: https://www.id.ee/en/article/list-of-urls-contacted-internally-by-the-id-card-software/
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "qdigidoc4"
      role: "macOS image and path observed at version 4.9.1; guarded to that exact path, with later App Store builds requiring validation."
      source: "https://www.auul.pri.ee/wiki/Mac_OS_X_operatsioonis%C3%BCsteemi_kasutamine_f%C3%BC%C3%BCsilise_MacBook_Air_M4_arvutiga"
      source_party: "third-party"
      image_path_guard: "/Applications/qdigidoc4.app/Contents/MacOS/qdigidoc4"
      detect: true
    paths:
    - value: "/Applications/qdigidoc4.app/Contents/MacOS/qdigidoc4"
      role: "Context-only macOS executable path observed at version 4.9.1; current App Store package scope needs verification."
      source: "https://www.auul.pri.ee/wiki/Mac_OS_X_operatsioonis%C3%BCsteemi_kasutamine_f%C3%BC%C3%BCsilise_MacBook_Air_M4_arvutiga"
      source_party: "third-party"
      detect: false
recent_research:
- title: Improper Verification of Cryptographic Signatures in libdigidocpp
  url: https://github.com/open-eid/libdigidocpp/security/advisories/GHSA-q2rc-qw4c-8gv5
  published_utc: '2026-11-17'
  scope_note: RIA advisory names DigiDoc4 through 4.11.1 and fixes it in 4.11.2; a specially crafted signed container
    can be presented as valid despite unbound document content.
- title: Improper OCSP Responder Certificate Validation in libdigidocpp
  url: https://github.com/open-eid/libdigidocpp/security/advisories/GHSA-vm5m-pv9w-mvm7
  published_utc: '2026-11-17'
  scope_note: RIA advisory names DigiDoc4 through 4.11.1 and fixes it in 4.11.2; a forged OCSP response can make
    a revoked certificate appear valid.
- title: DigiDoc improper signature verification
  url: https://app.opencve.io/cve/CVE-2026-103902
  published_utc: '2026-10-12'
  scope_note: ENISA CVE record names DigiDoc4 4.6.0 through versions before 4.11.0; separate from the two November
    advisories.
---

# DigiDoc4

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DigiDoc4). No exact current DigiDoc4 desktop CPE was verified; the three listed CVEs name DigiDoc4 directly and their affected version ranges are checked individually.

## Application brief

[RIA’s DigiDoc4](https://open-eid.github.io/admin/) signs and verifies ASiC-E and BDOC document containers, encrypts and decrypts documents, and manages Estonian ID-card PIN and PUK codes. It uses local cryptographic libraries and card components, but its trust decision also depends on remotely refreshed trust lists, certificate status, and timestamping. A client launch can indicate installed software; it does not establish that a signature was created, that a document was valid, or that an ID card was used. RIA offers distinct Microsoft Store and MSI deployment routes, and its administrator guide warns administrators to select one route per device group.

## Endpoint footprint

**macOS inventory.** Apple's [exact Mac App Store listing](https://apps.apple.com/cy/app/digidoc4/id1370791134) identifies **1370791134** as DigiDoc4 from RIA, version 4.11.2, requiring macOS 14 or later. RIA's [current architecture inventory](https://www.id.ee/en/developer-and-administrator/developers/id-software-architecture) lists the Mac App Store client as `qdigidoc4.app`, version 4.11.2.5444. In RIA's tagged [4.11.2 CMake project](https://github.com/open-eid/DigiDoc4-Client/blob/v4.11.2/CMakeLists.txt), the project name is `qdigidoc4`; its [Mac bundle build](https://github.com/open-eid/DigiDoc4-Client/blob/v4.11.2/client/CMakeLists.txt) uses that target, and its [Info.plist template](https://github.com/open-eid/DigiDoc4-Client/blob/v4.11.2/client/mac/Info.plist.cmake) sets `CFBundleExecutable` from the target executable name. An [independent Mac process listing](https://www.auul.pri.ee/wiki/Mac_OS_X_operatsioonis%C3%BCsteemi_kasutamine_f%C3%BC%C3%BCsilise_MacBook_Air_M4_arvutiga) observes `/Applications/qdigidoc4.app/Contents/MacOS/qdigidoc4` for version 4.9.1. These sources were reviewed **2026-12-22T19:58:34Z**. The macOS process hunt requires both `qdigidoc4` and the independently observed image path; this is a scoped product-family presence lead, not proof of a particular App Store package. A different installation location or later package layout can evade it, and the current Store build still needs signature and path review. Corroborate the installed bundle ID `ee.ria.qdigidoc4`, version, and signature before attribution. The macOS image is `qdigidoc4`, distinct from Windows `qdigidoc4.exe`.

The [current RIA architecture inventory](https://www.id.ee/en/developer-and-administrator/developers/id-software-architecture) lists **qdigidoc4.exe** as the DigiDoc4 Windows executable (version 4.11.2.5443 in the reviewed release). A [third-party examination of the 4.11.1 MSI Directory table](https://addremoveprograms.com/application/digidoc4/) reports **%ProgramFiles%\DigiDoc4 Client\qdigidoc4.exe** and an MSI UpgradeCode. The generated path search uses **C:\Program Files\DigiDoc4 Client\** for that installer family only; confirm architecture, actual directory, and package version before treating a miss as absence. The current Store package’s physical WindowsApps path was not verified and is not represented by that MSI path. RIA’s [admin guide](https://open-eid.github.io/admin/) also documents **%APPDATA%\RIA\qdigidoc4\config.json** after first launch; this user-data directory is useful in local file inventory but is not executable-path telemetry. The Open-EID bundled installer may also install **ID-updater** and an **id updater task**; neither by itself proves DigiDoc4 is present, because the bundle contains other ID software.

## Operating system support

RIA lists DigiDoc4 on [Windows, macOS, and Ubuntu](https://www.id.ee/en/id-software/id-software-computers/supported-operating-systems). The Windows chart alias is Microsoft Store product **9PFPFK4DJ1S6**; the macOS alias is the separate [Mac App Store product **1370791134**](https://apps.apple.com/cy/app/digidoc4/id1370791134). Apple requires macOS **14 or later**, while RIA's [component table](https://www.id.ee/en/developer-and-administrator/developers/id-software-architecture) lists macOS 14, 15, and 26 for its current release. Linux is distributed separately; its executable identity remains unreviewed here.

## Network telemetry

RIA’s [endpoint inventory](https://www.id.ee/en/article/list-of-urls-contacted-internally-by-the-id-card-software/) documents **id.eesti.ee/config.json** for central configuration, **eid-dd.ria.ee/ts** for timestamping, **eid-dd.ria.ee/mid** and **/sid/v2** for Mobile-ID and Smart-ID, and **siva.eesti.ee/V3/validate** for signature validation. It also lists European and national trust-list hosts and LDAP certificate searches. These domains serve multiple eID components, so a DNS or connection match alone does not prove DigiDoc4. Windows network hunts pair exact destinations with **qdigidoc4.exe** where process attribution is available; on Mac, correlate with the `qdigidoc4` bundle and signed package. Proxy, DNS, and EDR records may expose different URL granularity; inspect protocol, path, process tree, and configured service endpoints.

## Signing certificates

A [third-party inspection of the RIA ID software 26.8.27 Windows installer](https://addremoveprograms.com/application/eidsoftware/) reports signer **Riigi Infosüsteemi Amet**. This establishes an installer sample signer, not the certificate subject or fingerprint of the current Store-installed qdigidoc4.exe or Mac App Store bundle. No product-specific Mac code-signing Team ID or leaf certificate fingerprint was verified. The Windows signer-presence query therefore treats this name as a scoped lead and requires local Authenticode, package identity, version, and chain validation. Document-signing certificates and OCSP responder certificates handled by DigiDoc4 are separate from the application’s code-signing certificate.

## Company and iconography

[RIA](https://www.ria.ee/amet-uudised-ja-kontakt/amet-ja-juhtkond/ameti-ulesanded-ja-struktuur) is an Estonian government authority responsible for digital-state infrastructure and cyber security; it took the current **Riigi Infosüsteemi Amet** name on **1 June 2011**, following predecessor agencies. Country of origin is **Estonia**. The official [Microsoft Store listing](https://www.microsoft.com/et-ee/p/digidoc4/9pfpfk4dj1s6), [Mac App Store listing](https://apps.apple.com/cy/app/digidoc4/id1370791134), and [RIA launch guide](https://www.id.ee/en/article/you-wish-to-locate-digidoc4-id-software-on-your-computer/) are current icon and brand references; images are linked rather than redistributed. Procurement should confirm whether the relevant counterparty is RIA, an Estonian trust-service provider, or an integration partner; those entities have different responsibilities.

## Analyst notes

A process-name hit should be corroborated with signer, installed Store package or MSI UpgradeCode, path, hash, version, and user action. On macOS, confirm App Store ID **1370791134**, bundle ID `ee.ria.qdigidoc4`, and the actual executable path; the independent path observation is from version 4.9.1. Presence of a document container is not equivalent to verified validity. Two [November advisories](https://github.com/open-eid/libdigidocpp/security/advisories) show why signature-validation results from versions through 4.11.1 should be reconsidered when document integrity matters. Confirm the effective library and client version; the October issue has a different fixed-version boundary, **4.11.0**.

## TPRM intake considerations

**Potential risk.** The client processes identity credentials, locally held documents, and cryptographic evidence that may be relied on for legally significant approvals. Integrity of signature validation, certificate status, timestamping, and trust-list updates matters as much as confidentiality. Network restrictions or stale central configuration can affect verification, while unsupported clients may present incorrect trust decisions.

**Questions and evidence to request.**

- Identify the business owner, approved signing workflows, user groups, document classes, smart-card readers, Mobile-ID/Smart-ID dependencies, and retention of signed or encrypted containers.
- Record distribution route, installed version, signer and package identity, update cadence, rollback procedure, and how 4.11.2 or later is enforced across Store and MSI deployments.
- Review trust-service dependencies, jurisdiction, service availability, privacy notices, data-processing roles, subprocessors, incident notification, audit logs, and continuity arrangements.
- Define what happens when certificate-status, timestamp, LDAP, trust-list, or central-configuration endpoints are unavailable; require independent validation for high-impact signatures where policy demands it.

## CVEs published in the past six months

**Verified NVD product mentions: at least 5.** These CVEs were published from 2026-06-25 through 2026-12-25 UTC and mention this product explicitly; checked 2026-12-25T16:29:28Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-128979](https://nvd.nist.gov/vuln/detail/CVE-2026-128979) | 2026-11-17 | DigiDoc4 through 4.11.1 may accept a forged OCSP response because responder certificate EKU is insufficiently validated; fixed in 4.11.2. | 6.0 (v4.0, MEDIUM) |
| [CVE-2026-128978](https://nvd.nist.gov/vuln/detail/CVE-2026-128978) | 2026-11-17 | DigiDoc4 through 4.11.1 may accept a signed ASiC-E container whose document content is not referenced by the cryptographic signature; fixed in 4.11.2. | 6.0 (v4.0, MEDIUM) |
| [CVE-2026-103902](https://nvd.nist.gov/vuln/detail/CVE-2026-103902) | 2026-10-12 | DigiDoc4 4.6.0 to before 4.11.0 may display forged digital signatures as valid because signature verification is incomplete. | 7.5 (v3.1, HIGH) |
| [CVE-2026-70383](https://nvd.nist.gov/vuln/detail/CVE-2026-70383) | 2026-08-20 | DigiDoc4 4.0.0 before 4.11.0 has a path traversal vulnerability in the desktop client. | 8.4 (v4.0, HIGH) |
| [CVE-2026-59112](https://nvd.nist.gov/vuln/detail/CVE-2026-59112) | 2026-08-10 | DigiDoc4 4.7.0 before 4.8.2 can incorrectly verify a digital signature under unusual conditions. | 4.4 (v4.0, MEDIUM) |

## Threat intelligence and security research

- [Improper Verification of Cryptographic Signatures in libdigidocpp](https://github.com/open-eid/libdigidocpp/security/advisories/GHSA-q2rc-qw4c-8gv5) — RIA/Open-EID, 2026-11-17 (First party). DigiDoc4 through 4.11.1 can validate a crafted signed container whose document content was not bound to the signature; fixed in 4.11.2.
- [Improper OCSP Responder Certificate Validation in libdigidocpp](https://github.com/open-eid/libdigidocpp/security/advisories/GHSA-vm5m-pv9w-mvm7) — RIA/Open-EID, 2026-11-17 (First party). A revoked signing certificate can appear valid with a forged OCSP response; fixed in 4.11.2.
- [DigiDoc improper signature verification](https://app.opencve.io/cve/CVE-2026-103902) — ENISA CVE record via OpenCVE, 2026-10-12 (Third-party host). DigiDoc4 before 4.11.0 can display forged signatures as valid.

## Sources

- [RIA macOS DigiDoc4 component inventory](https://www.id.ee/en/developer-and-administrator/developers/id-software-architecture) (First party)
- [DigiDoc4 exact Mac App Store product 1370791134](https://apps.apple.com/cy/app/digidoc4/id1370791134) (Third party; Store identity and OS requirements)
- [RIA DigiDoc4 4.11.2 project name](https://github.com/open-eid/DigiDoc4-Client/blob/v4.11.2/CMakeLists.txt) (First party; source build scope)
- [RIA DigiDoc4 4.11.2 Mac bundle target and identifier](https://github.com/open-eid/DigiDoc4-Client/blob/v4.11.2/client/CMakeLists.txt) (First party; source build scope)
- [RIA DigiDoc4 4.11.2 Info.plist executable definition](https://github.com/open-eid/DigiDoc4-Client/blob/v4.11.2/client/mac/Info.plist.cmake) (First party; source build scope)
- [Observed macOS DigiDoc4 process path](https://www.auul.pri.ee/wiki/Mac_OS_X_operatsioonis%C3%BCsteemi_kasutamine_f%C3%BC%C3%BCsilise_MacBook_Air_M4_arvutiga) (Third party)
- [RIA ID software architecture](https://www.id.ee/en/developer-and-administrator/developers/id-software-architecture) (First party)
- [RIA administrator guide](https://open-eid.github.io/admin/) (First party)
- [RIA supported operating systems](https://www.id.ee/en/id-software/id-software-computers/supported-operating-systems) (First party)
- [RIA network endpoint inventory](https://www.id.ee/en/article/list-of-urls-contacted-internally-by-the-id-card-software/) (First party)
- [Microsoft Store DigiDoc4 listing](https://www.microsoft.com/et-ee/p/digidoc4/9pfpfk4dj1s6) (First-party store)
- [DigiDoc4 MSI installer analysis](https://addremoveprograms.com/application/digidoc4/) (Third party)
- [RIA ID software installer signing analysis](https://addremoveprograms.com/application/eidsoftware/) (Third party)
- [RIA history and remit](https://www.ria.ee/amet-uudised-ja-kontakt/amet-ja-juhtkond/ameti-ulesanded-ja-struktuur) (First party)
- [Open-EID DigiDoc4 source repository](https://github.com/open-eid/DigiDoc4-Client) (First party)
- [Open-EID signature validation advisory](https://github.com/open-eid/libdigidocpp/security/advisories/GHSA-q2rc-qw4c-8gv5) (First party)
- [Open-EID OCSP validation advisory](https://github.com/open-eid/libdigidocpp/security/advisories/GHSA-vm5m-pv9w-mvm7) (First party)
- [ENISA CVE record for 2026-103902](https://app.opencve.io/cve/CVE-2026-103902) (Third-party host)
