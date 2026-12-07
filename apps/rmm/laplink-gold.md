---
title: Laplink Gold
slug: laplink-gold
summary: Windows PC-to-PC remote control, file transfer and synchronization suite.
vendor: Laplink Software, Inc.
website: https://go.laplink.com/product/laplink-gold
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:46:10Z'
supported_os:
- name: Windows
  scope: Gold host and guest software; vendor product page lists Windows 10 and older Windows versions, while Windows
    11 compatibility is not established there.
  source: https://go.laplink.com/product/laplink-gold
  source_party: first-party
indicators:
  binaries:
  - value: Laplink.exe
    role: Laplink Gold Windows host/guest application.
    source: https://help.laplink.com/laplink-program-laplink-gold-pcmover-pcsync-etc.-will-not-launch.-error-program-has-stopped-working
    source_party: first-party
  - value: tsircusr.exe
    role: LOLRMM-listed companion with no verified product-specific installed path; excluded from generated detections.
    source: https://lolrmm.io/tools/laplink-gold/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Laplink\Laplink Gold\Laplink.exe
    role: Vendor-documented 32-bit Windows Gold executable.
    source: https://help.laplink.com/laplink-program-laplink-gold-pcmover-pcsync-etc.-will-not-launch.-error-program-has-stopped-working
    source_party: first-party
  - value: C:\Program Files (x86)\Laplink\Laplink Gold\Laplink.exe
    role: Vendor-documented 64-bit Windows Gold executable.
    source: https://help.laplink.com/laplink-program-laplink-gold-pcmover-pcsync-etc.-will-not-launch.-error-program-has-stopped-working
    source_party: first-party
  domains:
  - value: laplink.com
    role: Company, sales and support website; Gold can connect over customer LAN and other transports, so this is
      not a unique session destination.
    source: https://go.laplink.com/product/laplink-gold
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# Laplink Gold

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Laplink%20Gold). No exact current Laplink Gold product CPE and six-month CVE association were established in this review; do not infer a zero-vulnerability count.

## Application brief

Laplink Gold is a Windows connectivity suite with PC-to-PC remote control, file transfer and scheduled synchronization. A Gold installation can act as either the remote-control host or guest depending on its settings. The reviewed product page lists Windows 10 and older releases, and its support article identifies two architecture-specific Laplink.exe installation paths. Gold is a separate product from the cloud Laplink Everywhere service.

## Operating system support

The vendor lists Windows 10, 8, 7 and older Windows and Server releases for this Gold generation. It does not establish Windows 11, native macOS or native Linux Gold endpoint support. Browser or network access from another OS is not evidence of a native installed Gold agent.

## Endpoint footprint

The vendor support article identifies Laplink.exe under C:\Program Files\Laplink\Laplink Gold on 32-bit Windows and under C:\Program Files (x86)\Laplink\Laplink Gold on 64-bit Windows. The name alone overlaps older Laplink products, so the folder and file product metadata must agree. LOLRMM also lists tsircusr.exe, but its product-specific resident path was not established and it is excluded from auto-generated detection.

## Network telemetry

Laplink Gold can use customer LAN, Internet, cable and other PC-to-PC transports; a remote host is selected by the user. The vendor product page does not give a universal control-plane hostname for Gold. laplink.com is a public site and is excluded from network detections. Review process-bound remote peer, listening ports, account authentication and connection log instead.

## Signing certificates

No current Gold-specific signer or leaf certificate was established. The Outbyte Computing signer shown in the LOLRMM record is not supported by product-scoped evidence and is not promoted as Laplink Gold. Verify signed publisher, issuer and timestamp against the installed Laplink.exe.

## Company and iconography

Laplink Software traces its origin to Traveling Software in Bothell, Washington, founded in 1983, and now describes itself as a privately held company headquartered in Bellevue, United States. Its official Gold product page uses the Laplink wordmark and Gold product artwork. The company founding year does not imply the Gold edition existed in 1983.

## Analyst notes

A Gold image in the vendor path means remote-control capability is installed, but not that a session occurred. Inspect host/guest setting, authentication mode, startup and listening status, remote peers and file-transfer history. Gold is a legacy-generation product in the reviewed public page, so validate support and update availability before allowing a new install.

## TPRM intake considerations

Ask whether the deployed Gold generation is currently supported on the intended Windows release, how host access is authenticated, whether local or Laplink credentials are used, how file transfer and sync are restricted, and whether session and transfer audit logs are retained. Review encryption mode, firewall exposure, signed update provenance, vulnerability response, data handling and uninstall/offboarding controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No Gold-specific threat-intelligence, malware or security research article published in the past six months was verified. The reviewed source describes legitimate capability, not attacker use.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [LOLRMM Laplink Gold record](https://lolrmm.io/tools/laplink-gold/) (Third Party)
- [Laplink Gold product and supported Windows versions](https://go.laplink.com/product/laplink-gold) (First Party)
- [Laplink Gold executable paths](https://help.laplink.com/laplink-program-laplink-gold-pcmover-pcsync-etc.-will-not-launch.-error-program-has-stopped-working) (First Party)
- [Laplink company history](https://go.laplink.com/about-us) (First Party)
- [Laplink 40-year founding history](https://news.laplink.com/press-releases/laplink-software-celebrates-40-years-of-business-success) (First Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
