---
title: GoToMyPC
slug: gotomypc
vendor: GoTo
website: https://get.gotomypc.com/
summary: Hosted remote access to an enrolled office or home computer through a GoToMyPC Host.
category: rmm
supported_os:
- name: Windows
  scope: GoToMyPC Host and Viewer; host components in the vendor user guide are Windows-specific.
  source: https://www.gotoassist.com/images/ad/pdf/GoToMyPC_User_Guide_7.pdf
  source_party: first-party
- name: macOS
  scope: Vendor FAQ and user guide support a Mac host or client; this brief has not established the current Mac
    process/path.
  source: https://get.gotomypc.com/how-it-works/faq
  source_party: first-party
indicators:
  binaries:
  - value: g2host.exe
    role: Windows remote host process
    source: https://www.gotoassist.com/images/ad/pdf/GoToMyPC_User_Guide_7.pdf
    source_party: first-party
  - value: g2svc.exe
    role: Windows host loader/service
    source: https://www.gotoassist.com/images/ad/pdf/GoToMyPC_User_Guide_7.pdf
    source_party: first-party
  - value: g2comm.exe
    role: Host communications component
    source: https://www.gotoassist.com/images/ad/pdf/GoToMyPC_User_Guide_7.pdf
    source_party: first-party
  - value: g2fileh.exe
    role: Host file-transfer component
    source: https://www.gotoassist.com/images/ad/pdf/GoToMyPC_User_Guide_7.pdf
    source_party: first-party
  - value: g2tray.exe
    role: Host tray component
    source: https://www.gotoassist.com/images/ad/pdf/GoToMyPC_User_Guide_7.pdf
    source_party: first-party
  paths:
  - value: C:\Program Files (x86)\GoToMyPC\
    role: GoToMyPC host program directory; layout varies by historical Citrix builds
    source: https://lolrmm.io/tools/gotomypc/
    source_party: third-party
  domains:
  - value: gotomypc.com
    role: Vendor service domain shared by browser and agent use; context only
    source: https://lolrmm.io/tools/gotomypc/
    source_party: third-party
    detect: false
  - value: poll.gotomypc.com
    role: Historical GoToMyPC host broker in vendor white paper; current use unverified
    source: https://assets.cdngetgo.com/6f/c5/64eec2de41d5acc0b7dcf0699adf/gotomypc-security-white-paper-280959.pdf
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GoToMyPC
  scope_note: The reviewed exact GoToMyPC keyword query returned no NVD CPE records. This is not evidence of zero
    vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:38:53Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:49:56Z'
platform_indicators:
  macOS:
    processes: []
    paths: []
windows_process_path_guard: true
---

# GoToMyPC

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GoToMyPC). The reviewed exact GoToMyPC keyword query returned no NVD CPE records. This is not evidence of zero vulnerabilities.

## Application brief

GoToMyPC enrolls a host computer for remote keyboard, display, file-transfer and printing sessions. The Windows host includes a communications process, service loader, and separate file-transfer component. This product is distinct from LogMeIn Rescue and Resolve, already cataloged under their own product names.

## Endpoint footprint

The vendor user guide names `g2host.exe`, `g2svc.exe`, `g2comm.exe`, `g2fileh.exe` and `g2tray.exe` as GoToMyPC components needing firewall access. LOLRMM records a GoToMyPC installation folder; older Citrix-era layouts may differ. A current macOS host image and absolute path were not verified, so no Mac hunt is generated.

## Operating system support

- **Windows:** GoToMyPC Host and Viewer; host components in the vendor user guide are Windows-specific. ([source](https://www.gotoassist.com/images/ad/pdf/GoToMyPC_User_Guide_7.pdf), First party).
- **macOS:** Vendor FAQ and user guide support a Mac host or client; this brief has not established the current Mac process/path. ([source](https://get.gotomypc.com/how-it-works/faq), First party).

## Network telemetry

LOLRMM lists GoToMyPC service domains, but the parent domain also serves login and browser content. A vendor security white paper names `poll.gotomypc.com` as a host broker in a historical architecture; its current use is unverified. Both names remain context-only. Correlate process-bound traffic with an enrolled device and a support session.

## Signing certificates

Red Canary records `LogMeIn, Inc.` as a GoToMyPC code-signing publisher for observed Windows files. The currently installed leaf certificate was not verified; confirm signer and certificate in endpoint telemetry.

## Company and iconography

GoTo operates the GoToMyPC brand and uses its GoTo/GoToMyPC iconography in the official service pages. GoTo traces its current corporate lineage to LogMeIn, founded in 2003; this does not date the first GoToMyPC release. The vendor information form lists GoToMyPC among GoTo services.

## Analyst notes

An enrolled host allows access outside office hours. Confirm the host is an approved asset, review installer origin and account ownership, and correlate file transfers and session times with ticket and identity logs. A GoTo domain lookup alone is not product attribution.

## TPRM intake considerations

The service can expose an unattended desktop, clipboard, files and print output. For intake, request the host enrollment and revocation model, MFA and account recovery controls, session log retention, file-transfer audit, relay/data residency, technician access approvals, patching cadence and offboarding evidence. Ask how Mac hosts differ from Windows hosts and whether corporate admins can export session evidence.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:38:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://get.gotomypc.com/) (First party)
- [Product or indicator evidence](https://support.goto.com/download/goto-vendor-information-form-ire-pdf) (First party)
- [Product or indicator evidence](https://redcanaryco.github.io/surveyor/) (Third party)
- [Historical GoToMyPC security white paper](https://assets.cdngetgo.com/6f/c5/64eec2de41d5acc0b7dcf0699adf/gotomypc-security-white-paper-280959.pdf) (First party)
- [Product or indicator evidence](https://www.gotoassist.com/images/ad/pdf/GoToMyPC_User_Guide_7.pdf) (First party)
- [Product or indicator evidence](https://get.gotomypc.com/how-it-works/faq) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/gotomypc/) (Third party)
- [LOLRMM GoToMyPC record](https://lolrmm.io/tools/gotomypc/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
