---
title: AVG AntiVirus (Consumer)
slug: avg-antivirus
category: endpoint-security
summary: Consumer anti-malware for Windows and Mac, including Free and Internet Security editions.
vendor: AVG Technologies (Gen Digital)
website: https://www.avg.com/en-us/free-antivirus-download
updated: '2026-12-10'
updated_utc: '2026-12-10T16:12:34Z'
supported_os:
- name: Windows
  scope: AVG AntiVirus Free and AVG Internet Security current consumer editions.
  source: https://support.avg.com/SupportArticleView?urlName=AVG-Antivirus-FAQ
  source_party: first-party
- name: macOS
  scope: AVG AntiVirus and Internet Security Mac apps; Mac permissions and component names differ from Windows.
  source: https://support.avg.com/SupportArticleView?urlName=AVG-Antivirus-FAQ
  source_party: first-party
indicators:
  binaries:
  - value: AVGSvc.exe
    role: Windows AVG antivirus service named by AVG support.
    source: https://support.avg.com/SupportArticleView?urlname=AVG-Windows-user-mode-process-dump
    source_party: first-party
  - value: AvLaunch.exe
    role: 2026-observed AVG startup executable; pair with AVG Antivirus path and product inventory.
    source: https://analysepc.malekal.com/en/software/avg/
    source_party: third-party
  paths:
  - value: 'C:\Program Files\AVG\Antivirus\'
    role: 2026-observed AVG Windows installation folder.
    source: https://analysepc.malekal.com/en/software/avg/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: com.avg.daemon
      role: AVG AntiVirus/Internet Security Mac daemon reported by users in 2025 and 2026; corroborate the installed app and code signature.
      source: https://community.avg.com/t/com-avg-daemon-high-cpu-on-macos-macbook-air-m3/321141
      source_party: third-party
    paths: []
recent_research:
- title: CVE-2025-7010 — shared Gen Digital antivirus scanner denial of service
  url: https://opencve.alliance.unm.edu/cve/CVE-2025-7010
  published_utc: '2026-06-12'
  scope_note: Imported CNA record explicitly names AVG Antivirus before VPS 25021208.
- title: Norton, Avast, and AVG local privilege escalation via link following in Data Shredder
  url: https://nvd.nist.gov/vuln/detail/CVE-2026-6064
  published_utc: '2026-10-28'
  scope_note: CNA names Windows AVG Internet Security, not the Free edition or Mac app.
---

# AVG AntiVirus (Consumer)

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AVG%20AntiVirus). Historical AVG and Avast-owned product strings do not map the full current family.

## Application brief

[AVG's consumer FAQ](https://support.avg.com/SupportArticleView?urlName=AVG-Antivirus-FAQ) describes AVG AntiVirus Free and AVG Internet Security on Windows and macOS. Core functions include real-time malware and phishing protection, file and web scanning, and scheduled scans; the paid Internet Security edition adds capabilities that may change the running components. [AVG explains](https://support.avg.com/SupportArticleView?l=en&urlName=avg-antivirus-background-processes) that Windows protection uses multiple background processes rather than one monolith. This is a consumer product family, not an enterprise fleet-management agent.

## Endpoint footprint

**Windows:** [AVG support](https://support.avg.com/SupportArticleView?urlname=AVG-Windows-user-mode-process-dump) names `AVGSvc.exe` as the service, `AVGUI.exe` as the interface, and `afwServ.exe` as a firewall component for Internet Security. A [2026 independent endpoint inventory](https://analysepc.malekal.com/en/software/avg/) observes `AvLaunch.exe` and other components under `C:\Program Files\AVG\Antivirus\`. The generated searches use the documented service and recent startup image with the reviewed folder guard. These components can also appear with other Gen Digital software, so verify the installed product record.

**macOS:** [AVG's permission guide](https://support.avg.com/SupportArticleView?urlname=Allow-Mac-AVG-Antivirus-permissions) identifies the installed app as **AVG AntiVirus** in Applications and describes the `AVG Security` system extension, DNS proxy, Full Disk Access and Keychain certificate approval. [User reports in AVG's product forum, including April 2026](https://community.avg.com/t/com-avg-daemon-high-cpu-on-macos-macbook-air-m3/321141), identify the running `com.avg.daemon` process on Mac. The exact executable path was not confirmed, so verify the app and code signature before trusting a process hit.

## Operating system support

The [vendor FAQ](https://support.avg.com/SupportArticleView?urlName=AVG-Antivirus-FAQ) explicitly covers **Windows and macOS**. Mac uses its own app and permission model. AVG mobile products are separately named and do not imply this desktop image. A Linux tag on a shared-engine CVE should not be read as a current AVG consumer Linux installer.

## Network telemetry

[AVG's Mac setup guide](https://support.avg.com/SupportArticleView?urlname=Allow-Mac-AVG-Antivirus-permissions) says a DNS proxy can monitor visited sites for threats; its Windows and Mac products also update definitions and check cloud-backed content. No stable destination uniquely attributable to the desktop antivirus was verified. Network detections should correlate traffic with a verified AVG service or application, package path, subscription features, and DNS/proxy logs rather than a broad `avg.com` visit.

## Signing certificates

The [2026 endpoint inventory](https://analysepc.malekal.com/en/software/avg/) records **Gen Digital Inc.** as the observed signed publisher of its AVG Windows software. Its report is sample based and does not establish the current certificate serial, expiry, or fingerprint for `AVGSvc.exe` and `AvLaunch.exe`; these fields remain empty. A Mac Keychain trust certificate used for web protection is a different artifact from application code signing and must not be conflated with it.

## Company and iconography

[AVG's own company information](https://www.avg.com/en-dk/affiliate/become-an-avg-affiliate) dates founding to **1991**; [AVG support](https://community.avg.com/t/is-country-of-origin-for-avg-changed/249411) places its origin in **Czechoslovakia** (now Czech Republic). That support thread says 1990, conflicting with AVG's company page; the 1991 date is used here with the discrepancy recorded. AVG is now part of [Gen Digital's](https://newsroom.gendigital.com/2022-11-07-Introducing-Gen-The-Company-to-Power-Digital-Freedom) consumer brands. Its recognizable multicolor AVG mark should be checked against the vendor's current product art; icon resemblance is not a file-authenticity test.

## Analyst notes

Check the installed edition and protection state. `AVGSvc.exe` or `AvLaunch.exe` in the expected path is a presence lead only; require a trusted signature and matching inventory record. If the Mac DNS proxy or system extension is disabled, an installed app may provide reduced coverage.

## TPRM intake considerations

**Potential risk:** file and website inspection, DNS proxying, local trust certificates, cloud reputation, optional firewall control, and account-linked updates can expose browsing or endpoint details. **Intake evidence:** record the edition and legal entity, Mac permissions and certificate handling, sample/URL submission policy, hosting region and retention, account MFA, access roles, exclusion policy, coexistence with enterprise EDR, update/incident SLA, and uninstall plus account deletion. Verify whether Internet Security modules are active before evaluating their additional data flows.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T15:34:47Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-6064](https://nvd.nist.gov/vuln/detail/CVE-2026-6064) | 2026-10-28 | Windows AVG Internet Security Data Shredder link-following can allow local privilege escalation before 26.5.10933. | 7.3 (v3.1, HIGH) |
| [CVE-2025-7010](https://nvd.nist.gov/vuln/detail/CVE-2025-7010) | 2026-06-12 | Malformed PDF may trigger scanner stack overflow and denial of service before definitions VPS 25021208. | 5.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [CVE-2025-7010 — shared Gen Digital antivirus scanner denial of service](https://opencve.alliance.unm.edu/cve/CVE-2025-7010) — 2026-06-12 UTC; AVG Antivirus named by CNA.
- [Norton, Avast, and AVG local privilege escalation via link following in Data Shredder](https://nvd.nist.gov/vuln/detail/CVE-2026-6064) — 2026-10-28 UTC; Windows Internet Security edition only.

## Sources

- [AVG AntiVirus and Internet Security consumer FAQ](https://support.avg.com/SupportArticleView?urlName=AVG-Antivirus-FAQ) (First Party; product and OS scope)
- [AVG Windows process names](https://support.avg.com/SupportArticleView?urlname=AVG-Windows-user-mode-process-dump) (First Party)
- [AVG macOS permissions](https://support.avg.com/SupportArticleView?urlname=Allow-Mac-AVG-Antivirus-permissions) (First Party)
- [AVG 2026 Windows endpoint inventory](https://analysepc.malekal.com/en/software/avg/) (Third Party; path, startup file, signed-publisher lead)
- [AVG Mac daemon user observations](https://community.avg.com/t/com-avg-daemon-high-cpu-on-macos-macbook-air-m3/321141) (Third Party)
- [AV-Comparatives July–October 2026 test](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) (Third Party; tested AVG Free)
