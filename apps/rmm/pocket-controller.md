---
title: SOTI Pocket Controller
slug: pocket-controller
vendor: SOTI Inc.
website: https://soti.net/products/soti-pocket-controller/
summary: Retired SOTI remote-control console installed on Windows computers to support mobile devices; vendor support
  ended in 2020.
category: rmm
supported_os:
- name: Windows
  scope: Operator-side Pocket Controller Professional console for remote support of mobile devices; no longer supported.
  source: https://soti.net/products/soti-pocket-controller/
  source_party: first-party
indicators:
  binaries:
  - value: PocketController.exe
    role: Windows operator console for SOTI Pocket Controller Professional
    source: https://www.processchecker.com/file/PocketController.exe.html
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\SOTI\Pocket Controller-Pro\
    role: Observed 64-bit Windows console directory for historical 6.0 builds
    source: https://www.processchecker.com/file/PocketController.exe.html
    source_party: third-party
    detect: true
  - value: C:\Program Files (x86)\SOTI\Pocket Controller-Pro\
    role: Observed 32-bit Windows console directory for historical 6.0 builds
    source: https://www.processchecker.com/file/PocketController.exe.html
    source_party: third-party
    detect: true
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-08'
updated_utc: '2026-12-08T22:01:14Z'
---

# SOTI Pocket Controller

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:soti:pocket_controller-professional:5.0:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pocket%20Controller-Professional). Historical NVD CPE is for Pocket Controller-Professional 5.0 and the mobile-device support package; it does not map all 6.x Windows operator console builds or successor SOTI XSight.

## Application brief

SOTI Pocket Controller was an early remote-control and support product for mobile devices. The Windows Pocket Controller Professional application served as the operator console; the controlled endpoint was a mobile device, rather than an automatically managed Windows host. SOTI says it retired all Android and Windows iterations in 2020 and provides no more support or updates, with SOTI XSight as the successor path. [Product retirement](https://soti.net/resources/blog/2020/happy-retirement-to-soti-pocket-controller/).

## Endpoint footprint

Historical Windows samples show `PocketController.exe` in `C:\Program Files\SOTI\Pocket Controller-Pro\` and the corresponding `Program Files (x86)` directory. Those are Windows console artifacts seen in versions around 6.0, not evidence of a Windows managed agent. Separate SOTI Pocket Controller for Android folders and SOTI XSight components should not be merged into this process inventory. No macOS or Linux Pocket Controller console was established.

## Operating system support

- **Windows:** Operator-side Pocket Controller Professional console for remote support of mobile devices; no longer supported. ([source](https://soti.net/products/soti-pocket-controller/); first-party).

## Network telemetry

The reviewed SOTI product page describes remote control of mobile devices but does not supply a stable service domain or universal connection protocol for these legacy Windows console builds. A historical vulnerability names port 5492 for Pocket Controller-Professional 5.0 on PDA devices; that is version-specific context, not a general detection for the Windows console. [Historical CVE](https://nvd.nist.gov/vuln/detail/CVE-2005-4152).

## Signing certificates

No current or historical leaf certificate was verified for the sampled `PocketController.exe` builds. File metadata names SOTI Inc. as the product vendor, which does not establish code-signing status. Check the exact binary and version when triaging a legacy installation.

## Company and iconography

SOTI says it was [founded in 1995 in Canada](https://soti.net/about/faq/About-SOTI) by Carl Rodrigues and identifies Pocket Controller as its first product in its [media kit](https://soti.net/resources/media-kit/). The historic Pocket Controller product name and SOTI mark appear on the [retirement page](https://soti.net/products/soti-pocket-controller/); XSight branding refers to a successor product, not this executable.

## Analyst notes

These indicators are application-presence leads. Confirm complete executable path, installed version, source package, signer, management owner, and an approved support record before attributing authorized use. An indicator hit alone does not prove a successful remote session or malicious intent.

## TPRM intake considerations

This is a retired product with no support or updates since 2020. An intake review should require an inventory of remaining Windows consoles and controlled mobile devices, the business reason for retention, network isolation, approved replacement timing, and the ability to remove legacy credentials and clients. Evaluate the old 5.0 vulnerability against exact installed versions; do not apply it automatically to all Pocket Controller builds or to XSight.

**Intake evidence requests**

- Show the installer or package, exact version, publisher, signer, and update chain.
- Document remote-access consent, role permissions, MFA, and session audit retention.
- List endpoint data collected, transfer endpoints, residency, and deletion procedures.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:01:14Z. The NVD API could not be queried directly from this research environment. CVE-2005-4152 is a historical 2005 publication outside this six-month window. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No new Pocket Controller-specific threat or malware article published in the six months from 2026-06-08 through 2026-12-08 UTC was verified. `CVE-2005-4152` was published in 2005, outside the six-month CVE table, and is documented here solely as historical risk context.

## Credits and sources

- [https://soti.net/products/soti-pocket-controller/](https://soti.net/products/soti-pocket-controller/) (First party)
- [https://soti.net/resources/blog/2020/happy-retirement-to-soti-pocket-controller/](https://soti.net/resources/blog/2020/happy-retirement-to-soti-pocket-controller/) (First party)
- [https://soti.net/about/faq/About-SOTI](https://soti.net/about/faq/About-SOTI) (First party)
- [https://soti.net/resources/media-kit/](https://soti.net/resources/media-kit/) (First party)
- [https://www.processchecker.com/file/PocketController.exe.html](https://www.processchecker.com/file/PocketController.exe.html) (Third party)
- [https://www.processlibrary.com/en/directory/files/cli/428631/](https://www.processlibrary.com/en/directory/files/cli/428631/) (Third party)
- [https://nvd.nist.gov/vuln/detail/CVE-2005-4152](https://nvd.nist.gov/vuln/detail/CVE-2005-4152) (Third party)
- [https://lolrmm.io/tools/pocket-controller/](https://lolrmm.io/tools/pocket-controller/) (Third party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pocket%20Controller-Professional](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pocket%20Controller-Professional) (Third party)
