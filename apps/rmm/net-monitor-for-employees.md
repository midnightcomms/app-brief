---
title: Net Monitor for Employees Pro
slug: net-monitor-for-employees
category: rmm
summary: Workforce monitoring console and endpoint agent with remote desktop, shell, file, and restriction controls.
vendor: EduIQ d.o.o.
website: https://networklookout.com/
supported_os:
- name: Windows
  scope: Installed Net Monitor Agent service on monitored workstations; Console is a separate role.
  source: https://networklookout.com/downloads.htm
  source_party: first-party
- name: macOS
  scope: Agent and Console packages are available; resident process/path not verified.
  source: https://networklookout.com/downloads.htm
  source_party: first-party
- name: Linux
  scope: Agent and Console packages are available; resident process/path not verified.
  source: https://networklookout.com/downloads.htm
  source_party: first-party
indicators:
  binaries:
  - value: nmep_ctrlagentsvc.exe
    role: Windows Agent service image in a documented historical build.
    source: https://www.exploit-db.com/exploits/42141
    source_party: third-party
  paths:
  - value: C:\Program Files\Net Monitor for Employees Pro\bin\nmep_ctrlagentsvc.exe
    role: Agent service ImagePath observed in the historical 5.3.4 advisory.
    source: https://www.exploit-db.com/exploits/42141
    source_party: third-party
  - value: C:\Program Files (x86)\Net Monitor for Employees Pro
    role: Current vendor-documented default Agent data/install root; context only.
    source: https://networklookout.com/faq.htm
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:02:37Z'
---

# Net Monitor for Employees Pro

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Net%20Monitor%20for%20Employees%20Pro). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

Net Monitor for Employees Pro is sold as workforce monitoring software. Its installed Agent feeds a separate Console that can view and record screens, remotely control the desktop, run shell commands, transfer files and apply restrictions. These interactive administrative capabilities explain its LOLRMM classification, while the privacy implications make it materially different from a conventional MSP RMM agent. [EduIQ d.o.o.](https://networklookout.com/) publishes the product; [LOLRMM](https://lolrmm.io/tools/net-monitor-for-employees/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `nmep_ctrlagentsvc.exe` — Windows Agent service image in a documented historical build. ([third party](https://www.exploit-db.com/exploits/42141))

**Windows folders and paths**

- `C:\Program Files\Net Monitor for Employees Pro\bin\nmep_ctrlagentsvc.exe` — Agent service ImagePath observed in the historical 5.3.4 advisory. ([third party](https://www.exploit-db.com/exploits/42141))
- `C:\Program Files (x86)\Net Monitor for Employees Pro` — Current vendor-documented default Agent data/install root; context only. ([first party](https://networklookout.com/faq.htm))

**macOS evidence gap.** The publisher supports macOS, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No macOS process/path detection is generated.

**Linux evidence gap.** The publisher supports Linux, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No Linux process/path detection is generated.

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

The local Console contacts monitored Agents on TCP 4495 by default according to the vendor help. Cloud subscription deployments can have a different relay path. The publisher states that on-premises monitoring content remains on the customer network; license checks send limited licensing and installation identifiers to EduIQ. No universal agent DNS hostname was verified, so this card produces no domain-only detection.

## Signing certificates

No product-specific signer name or complete leaf certificate was established. Confirm Authenticode or platform code-signing metadata on the installed build before creating signer-based rules.

## Company and iconography

The license terms identify EduIQ d.o.o. in Slovenia as the legal publisher; a third-party company profile dates NetworkLookout to 2004. The official site uses the Net Monitor for Employees Pro product name and screen-monitoring imagery. Console and Agent are separate roles, and the vendor allows customized service/process names in some deployments.

## Analyst notes

The fixed service path belongs to a historical release and may not describe the current x86 package. Investigate the Agent service name/ImagePath, Console connection, customized process names, remote shell/file actions and whether user monitoring was authorized. A 2026 Huntress case reported abuse of this legitimate product with SimpleHelp, but it is outside the current six-month research window.

## TPRM intake considerations

This product can capture screens, keystrokes, browser activity, audio and files. Ask for the legal basis and worker notice for each data type, purpose limitation, who can view live feeds or take remote control, consent requirements, encryption, retention/deletion, recording location, DPA and cross-border transfers, console authentication, agent password management and the procedure for removing surveillance from a device.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:02:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [LOLRMM Net Monitor for Employees Pro record](https://lolrmm.io/tools/net-monitor-for-employees/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Vendor feature and OS overview](https://networklookout.com/) (first party)
- [Agent and Console packages](https://networklookout.com/downloads.htm) (first party)
- [Vendor local Agent and data storage FAQ](https://networklookout.com/faq.htm) (first party)
- [Vendor licensing/privacy explanation](https://networklookout.com/doc/NetMonitorForEmployeesPro_GDPR.pdf) (first party)
- [Historical Agent service ImagePath](https://www.exploit-db.com/exploits/42141) (third party)
