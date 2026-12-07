---
title: RemotePC
slug: remotepc
vendor: IDrive Inc.
website: https://www.remotepc.com/
summary: Cloud-connected remote desktop host and viewer with always-on access and file transfer.
category: rmm
supported_os:
- name: Windows
  scope: Full-suite, host and viewer editions.
  source: https://www.remotepc.com/download
  source_party: first-party
- name: macOS
  scope: Full-suite, host and viewer editions.
  source: https://www.remotepc.com/download
  source_party: first-party
- name: Linux
  scope: RemotePC Linux packages; exact runtime names depend on edition.
  source: https://www.remotepc.com/download
  source_party: first-party
indicators:
  binaries:
  - value: RemotePCService.exe
    role: Windows host service
    source: https://login.remotepc.com/faq_firewall
    source_party: first-party
  - value: RemotePCDesktop.exe
    role: Windows desktop session component
    source: https://login.remotepc.com/faq_firewall
    source_party: first-party
  - value: RemotePCUI.exe
    role: Windows user interface
    source: https://login.remotepc.com/faq_firewall
    source_party: first-party
  - value: RPCDownloader.exe
    role: Windows updater/downloader
    source: https://login.remotepc.com/faq_firewall
    source_party: first-party
    detect: false
  - value: RemotePCLauncher.exe
    role: Windows launch component
    source: https://login.remotepc.com/faq_firewall
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\RemotePC\
    role: LOLRMM-observed Windows install folder; architecture may vary
    source: https://lolrmm.io/tools/remotepc/
    source_party: third-party
  domains:
  - value: remotepc.com
    role: Vendor cloud and website family; correlate to process
    source: https://login.remotepc.com/faq_firewall
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemotePC
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:44:31Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:44:31Z'
platform_indicators:
  macOS:
    processes:
    - value: RemotePCSuite
      role: Mac Consumer/SOHO and Team client
      source: https://login.remotepc.com/faq_firewall
      source_party: first-party
    - value: RemotePCDesktop
      role: Mac desktop component
      source: https://login.remotepc.com/faq_firewall
      source_party: first-party
    - value: RemoteDPCService
      role: Mac service name as spelled in vendor firewall guide
      source: https://login.remotepc.com/faq_firewall
      source_party: first-party
    - value: RemotePCHost
      role: Mac Enterprise host edition
      source: https://login.remotepc.com/faq_firewall
      source_party: first-party
    paths: []
  Linux:
    processes: []
    paths: []
windows_process_path_guard: true
---

# RemotePC

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemotePC). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

RemotePC enrolls a host for browser or native-app remote desktop, with host-only, viewer-only and full-suite packages. Its client supports file transfer, remote printing and command-line administration in some plans. Mac executable names differ between consumer/team and enterprise roles; Linux support is documented but exact current runtime files were not confirmed.

## Endpoint footprint

The vendor firewall guide names Windows `RemotePCService.exe`, `RemotePCDesktop.exe`, `RemotePCUI.exe` and support files. It separately lists Mac `RemotePCSuite`, `RemotePCDesktop`, `RemoteDPCService` and Enterprise `RemotePCHost`. LOLRMM records a Windows Program Files folder. The Linux package is not promoted to process/path indicators until its installed image is verified.

## Operating system support

- **Windows:** Full-suite, host and viewer editions. ([source](https://www.remotepc.com/download), First party).
- **macOS:** Full-suite, host and viewer editions. ([source](https://www.remotepc.com/download), First party).
- **Linux:** RemotePC Linux packages; exact runtime names depend on edition. ([source](https://www.remotepc.com/download), First party).

## Network telemetry

The vendor guide allows TCP 443 to `*.remotepc.com`; the public domain also serves login and downloads. Bind FQDN traffic to RemotePC processes and an enrolled host/session before claiming presence.

## Signing certificates

LOLRMM observed `IDrive, Inc.` as signer on Windows RemotePC samples. Confirm current Authenticode and macOS Developer ID subjects on installed builds.

## Company and iconography

IDrive Inc. says it is based in Calabasas, California; its 2013 company-renaming release says predecessor Pro Softnet began in 1995 in the United States. RemotePC uses its own blue remote-access mark, distinct from the IDrive backup brand.

## Analyst notes

Separate host service from viewer and updater, then correlate account enrollment, unattended key configuration and remote file/command activity. A browser visit to RemotePC is not evidence of the host service.

## TPRM intake considerations

Ask for always-on device enrollment/revocation, MFA and personal-key recovery, session recording/retention, host consent, file-transfer and command-shell controls, relay geography, endpoint signing, cross-plan feature differences and admin log export.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:44:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.remotepc.com/) (First party)
- [Product or indicator evidence](https://www.idrive.com/online-backup-company) (First party)
- [Product or indicator evidence](https://www.prnewswire.com/news-releases/pro-softnet-corporation-announces-company-name-change-to-idrive-inc-213383481.html) (Third party)
- [Product or indicator evidence](https://www.remotepc.com/download) (First party)
- [Product or indicator evidence](https://login.remotepc.com/faq_firewall) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/remotepc/) (Third party)
- [LOLRMM RemotePC record](https://lolrmm.io/tools/remotepc/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
