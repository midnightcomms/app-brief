---
title: I'm InTouch
slug: i-m-intouch
vendor: 01 Communique Laboratory Inc.
website: https://01com.com/imintouch-remote-pc-desktop/
summary: Windows host remote-access software with browser and viewer clients; documented endpoint
  binaries are from legacy versions.
category: rmm
supported_os:
- name: Windows
  scope: Remote computer host for I’m InTouch desktop access; file paths are documented in older
    Windows product guides.
  source: https://01com.com/imintouch-remote-pc-desktop/
  source_party: first-party
indicators:
  binaries:
  - value: IIT.exe
    role: I’m InTouch host program in vendor firewall configuration guide.
    source: https://www.01com.com/pdf/zonealarm.pdf#page=2
    source_party: first-party
    detect: true
  - value: Rdesktop.exe
    role: Remote desktop component in older Windows host package; generic name, context only.
    source: https://www.01com.com/pdf/zonealarm.pdf#page=2
    source_party: first-party
    detect: false
  - value: Agent.exe
    role: Older bundled Webserver agent; generic name, context only.
    source: https://www.01com.com/pdf/zonealarm.pdf#page=2
    source_party: first-party
    detect: false
  - value: Apache.exe
    role: Older bundled webserver process; generic name, context only.
    source: https://www.01com.com/pdf/zonealarm.pdf#page=2
    source_party: first-party
    detect: false
  - value: Outlk01.exe
    role: Older Outlook integration component.
    source: https://www.01com.com/pdf/zonealarm.pdf#page=2
    source_party: first-party
    detect: false
  - value: 01updt.exe
    role: Older product updater.
    source: https://www.01com.com/pdf/zonealarm.pdf#page=2
    source_party: first-party
    detect: false
  - value: OEREMOTE.EXE
    role: Older Outlook Express integration component.
    source: https://www.01com.com/pdf/zonealarm.pdf#page=2
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\01 Com\I'm InTouch\BIN\IIT.exe
    role: Legacy Windows host executable path.
    source: https://www.01com.com/pdf/zonealarm.pdf#page=2
    source_party: first-party
    detect: true
  domains:
  - value: 01com.com
    role: Publisher product website only; access tenant and service destination require validation.
    source: https://01com.com/imintouch-remote-pc-desktop/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=I%27m%20InTouch
  scope_note: Exact product searches for I’m InTouch returned zero NVD CPE dictionary entries; no
    reliable CPE-mapped CVE count is available.
cve_snapshot:
  checked_utc: '2026-12-08T22:05:22Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
windows_process_path_guard: true
---

# I'm InTouch

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=I%27m%20InTouch). Exact product searches for I’m InTouch returned zero NVD CPE dictionary entries; no reliable CPE-mapped CVE count is available.

## Application brief

[I’m InTouch](https://01com.com/imintouch-remote-pc-desktop/) gives a user access to a Windows host computer through remote desktop and browser-access workflows. The publisher’s [product brochure](https://www.01com.com/pdf/brochures/IIT%20Brochure.pdf#page=2) still identifies the offering as secure remote access. A local host component runs on the computer being controlled; browser visits from a viewer device do not establish local installation. This profile is scoped to the Windows host package rather than the separate I’m OnCall support offering.

## Endpoint footprint

An older [publisher firewall guide](https://www.01com.com/pdf/zonealarm.pdf#page=2) identifies `IIT.exe` at `C:\Program Files\01 Com\I'm InTouch\BIN` and names `Rdesktop.exe`, `Outlk01.exe`, `OEREMOTE.EXE`, `01updt.exe`, and bundled `Agent.exe` and `Apache.exe` in related product folders. The generic names are context only. A second [publisher guide](https://www.01com.com/pdf/Norton_2010.pdf#page=3) corroborates the `IIT.exe` path in a 2009-era installation. These names and paths should be treated as legacy footprint evidence until a current installer is inspected.

**Windows executable names:** `IIT.exe` (detected with full path), `Rdesktop.exe`, `Agent.exe`, `Apache.exe`, `Outlk01.exe`, `01updt.exe`, `OEREMOTE.EXE` (legacy context). **Windows folders:** `C:\Program Files\01 Com\I'm InTouch\BIN`, `C:\Program Files\01 Com\Webserver` (legacy).

## Operating system support

- **Windows:** Documented desktop host for I’m InTouch ([publisher product](https://01com.com/imintouch-remote-pc-desktop/), [host-file guide](https://www.01com.com/pdf/zonealarm.pdf#page=2)). A Linux server edition is a separate deployment role; no macOS or Linux desktop-host executable was established for this card.

## Network telemetry

The host connects through the publisher’s remote-access architecture; relay destination and port depend on the deployed edition and account. The legacy firewall guide names components that need network access, but this does not establish a durable domain IOC. Correlate full host path, observed session traffic and an authorized remote-access account.

## Signing certificates

No current Authenticode signer or leaf certificate fingerprint was verified for `IIT.exe` or its bundled components. The publisher identity in old file metadata does not substitute for certificate verification on installed versions.

## Company and iconography

[01 Communique’s filed financial statements](https://newsfile.futunn.com/public/NN-PersistNoticeAttachment/7781/20241214/SEDAR_PLUS/CSA_SEDAR_NOTICE_RECORD_ID_1860407.pdf#page=9) say the company was incorporated in Ontario, Canada, in October 1992 and explicitly identify the I’m InTouch remote-access business. The product uses the 01 Communique and I’m InTouch marks; a legacy firewall screenshot shows a green circular application icon. Icons are presentation context, not presence evidence.

## Analyst notes

The fixed path is a strong version-scoped presence lead, while the bare `IIT.exe` name could be impersonated. Older manuals include webserver and mail-integration components that may not ship in modern editions. Verify the current package before inferring absence from missing legacy files or making a claim about current Windows support versions.

## TPRM intake considerations

Ask which host editions are licensed, whether the service routes through publisher infrastructure, MFA and device binding, encryption and key custody, unattended-access policies, session logging and retention, clipboard/file-transfer controls, patch and end-of-life commitments, data residency, support access, subprocessors and host-agent removal on offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:05:22Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No I’m InTouch-specific security or malware research story published during this six-month window was verified in this pass.

## Sources and credits

- [Publisher product page](https://01com.com/imintouch-remote-pc-desktop/) (first-party)
- [Current product brochure](https://www.01com.com/pdf/brochures/IIT%20Brochure.pdf#page=2) (first-party)
- [Legacy Windows host component paths](https://www.01com.com/pdf/zonealarm.pdf#page=2) (first-party)
- [Second legacy host-file guide](https://www.01com.com/pdf/Norton_2010.pdf#page=3) (first-party)
- [01 Communique financial statement](https://newsfile.futunn.com/public/NN-PersistNoticeAttachment/7781/20241214/SEDAR_PLUS/CSA_SEDAR_NOTICE_RECORD_ID_1860407.pdf#page=9) (third-party mirror of company filing)
- [LOLRMM I’m InTouch record](https://lolrmm.io/tools/im-intouch/) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
