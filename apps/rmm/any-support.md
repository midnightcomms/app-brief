---
title: AnySupport
slug: any-support
vendor: KOINO Co., Ltd.
website: https://anysupport.net/
summary: KOINO attended remote support product for Windows and macOS customer devices and support
  operators.
category: rmm
supported_os:
- name: Windows
  scope: Current publisher download center offers Windows customer and support-operator programs;
    observed executable evidence is historical.
  source: https://anysupport.net/download.php?lang=en
  source_party: first-party
- name: macOS
  scope: Current publisher download center offers macOS customer and support-operator programs; installed
    executable/path not verified.
  source: https://anysupport.net/download.php?lang=en
  source_party: first-party
indicators:
  binaries:
  - value: KoinoHost.exe
    role: Historical AnySupport customer host executable; product linkage is supported by observed
      AnySupport path.
    source: https://www.herdprotect.com/koinohost.exe-e4301669e8e52baf91e7e3306d11185f91d8f549.aspx
    source_party: third-party
    detect: true
  - value: koinoasserver.exe
    role: Historical AnySupport support-operator process in a separate observed package.
    source: https://www.herdprotect.com/koinoasserver.exe-4dab28959f40775d37b7000a062e38c27ad1adb2.aspx
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: anysupport.net
    role: Publisher website, not a verified session relay hostname.
    source: https://anysupport.net/company_info.php?lang=en
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:anysupport:anysupport:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AnySupport
  scope_note: NVD identifies AnySupport as a product; its virtual-match query returns one 2021 Windows
    directory traversal CVE, outside this six-month window. The current package version was not established.
cve_snapshot:
  checked_utc: '2026-12-08T22:04:26Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
---

# AnySupport

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:anysupport:anysupport:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AnySupport). NVD identifies AnySupport as a product; its virtual-match query returns one 2021 Windows directory traversal CVE, outside this six-month window. The current package version was not established.

## Application brief

AnySupport is KOINO’s enterprise remote-support service. The [publisher](https://anysupport.net/company_info.php?lang=en) distinguishes AnySupport from its separate PCAny personal remote-access offering. The current [download center](https://anysupport.net/download.php?lang=en) splits customer and support-operator packages for Windows and macOS, plus separate mobile products. The Windows artifact below is tied to an older host package; this card does not assume that its filename describes every current installer.

## Endpoint footprint

A [third-party file observation](https://www.herdprotect.com/koinohost.exe-e4301669e8e52baf91e7e3306d11185f91d8f549.aspx) identifies `KoinoHost.exe` as KOINO Host Application version 4 and records an `anysupport\host_kr_sk` directory below a variable Windows temporary folder. A separate [older file observation](https://www.herdprotect.com/koinoasserver.exe-4dab28959f40775d37b7000a062e38c27ad1adb2.aspx) identifies `koinoasserver.exe` under a user roaming `koino\anysupport\supporter_kr_road` tree. Those variable, historical locations are not suitable as fixed installation paths. No current Windows fixed directory, macOS process name or macOS installed path was verified. Distinguish customer host from support-operator components when validating an endpoint.

**Windows executable names:** `KoinoHost.exe` (historical host presence lead); `koinoasserver.exe` (historical support-operator context). **Windows folder names:** `anysupport\host_kr_sk`, `koino\anysupport\supporter_kr_road` (observed historical, variable parent paths). **macOS process and folder names:** not yet verified.

## Operating system support

- **Windows:** Customer and operator programs. ([first-party download center](https://anysupport.net/download.php?lang=en)).
- **macOS:** Customer and operator programs. ([first-party download center](https://anysupport.net/download.php?lang=en)); installed image name remains unverified.

## Network telemetry

AnySupport brokers attended support sessions through deployment-specific service infrastructure. The published download page proves available packages but does not identify a universal session relay. Treat traffic to `anysupport.net` as website context only and correlate session connections with a verified KOINO process and approved support ticket.

## Signing certificates

The [historical host sample](https://www.herdprotect.com/koinohost.exe-e4301669e8e52baf91e7e3306d11185f91d8f549.aspx) reports Authenticode signer **KOINO Co.,Ltd.** with a VeriSign-issued certificate valid in 2009–2010; the separate [supporter sample](https://www.herdprotect.com/koinoasserver.exe-4dab28959f40775d37b7000a062e38c27ad1adb2.aspx) reports the same signer name with a 2010–2012 certificate. These expired certificate observations do not prove a current signer or supply a verified leaf SHA-256 fingerprint. Inspect current packages locally before signer-based rules.

## Company and iconography

KOINO’s [company page](https://anysupport.net/company_info.php?lang=en) identifies AnySupport as its enterprise remote-support product. A [publisher proposal](https://www.anysupport.net/download/doc/kr/AnySupport_VideoEdition_proposal.pdf#page=15) dates KOINO’s founding to May 2000 and locates it in Seoul, South Korea. The proposal places AnySupport above a central KOINO brand mark in its product-family diagram; that historical presentation is branding context, not software telemetry.

## Analyst notes

The distinct `KoinoHost.exe` basename is a useful lead for older packages, but this sample’s compile era and temporary folder placement limit current coverage. Confirm full path, product metadata, signer, package version and session role. The supported macOS package has no confirmed local process artifact, so a macOS detection cannot be safely inferred from Windows names.

## TPRM intake considerations

Ask how attended consent works, whether unattended agents are offered, operator authentication and MFA, session recording and retention, remote file transfer and clipboard permissions, tenant separation, relay and data residency, encryption, support subcontractors, package update cadence, signing practices, security reporting and deprovisioning. Confirm the version that corrected the older Windows traversal issue.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-08 through 2026-12-08 UTC and associated with the mapped CPE family; checked 2026-12-08T22:04:26Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No AnySupport-specific security or malware research story published during this six-month window was verified in this pass.

## Sources and credits

- [Current Windows and macOS downloads](https://anysupport.net/download.php?lang=en) (first-party)
- [KOINO company and product identity](https://anysupport.net/company_info.php?lang=en) (first-party)
- [KOINO founding and product-family proposal](https://www.anysupport.net/download/doc/kr/AnySupport_VideoEdition_proposal.pdf#page=15) (first-party)
- [Observed older customer host file](https://www.herdprotect.com/koinohost.exe-e4301669e8e52baf91e7e3306d11185f91d8f549.aspx) (third-party)
- [Observed older support-operator file](https://www.herdprotect.com/koinoasserver.exe-4dab28959f40775d37b7000a062e38c27ad1adb2.aspx) (third-party)
- [NVD AnySupport CVE](https://nvd.nist.gov/vuln/detail/CVE-2020-7861) (third-party government)
- [LOLRMM Any Support record](https://lolrmm.io/tools/any-support/) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
