---
title: Avast Antivirus and Avast One
slug: avast-antivirus
category: endpoint-security
summary: Consumer anti-malware family spanning Avast Free Antivirus, Premium Security, and Avast One.
vendor: Avast Software s.r.o. (Gen Digital)
website: https://www.avast.com/en-us/avast-one
updated: '2026-12-10'
updated_utc: '2026-12-10T16:12:34Z'
supported_os:
- name: Windows
  scope: Avast Free Antivirus and Premium Security 26.x; Avast One 26.x can install Avast Antivirus plus optional modules.
  source: https://support.avast.com/avast/en/us/home/current/solutions/system-requirements?option=mac
  source_party: first-party
- name: macOS
  scope: Avast Free Antivirus or Premium Security 16.x and Avast One 26.x for Mac use Mac-specific components.
  source: https://support.avast.com/avast/en/us/home/current/solutions/system-requirements?option=mac
  source_party: first-party
- name: Android
  scope: Avast One mobile application; no Windows process implication.
  source: https://support.avast.com/avast/en/us/home/current/solutions/system-requirements?option=mac
  source_party: first-party
- name: iOS
  scope: Avast One mobile application; no Windows process implication.
  source: https://support.avast.com/avast/en/us/home/current/solutions/system-requirements?option=mac
  source_party: first-party
indicators:
  binaries:
  - value: AvastSvc.exe
    role: Avast Antivirus Windows service, documented for Free and Premium Security; also observed in 2026 inventories.
    source: https://support.avast.com/en-ww/article/56/
    source_party: first-party
  - value: aswEngSrv.exe
    role: 2026-observed antivirus engine service in Avast or Avast Suite directories; edition must be confirmed locally.
    source: https://analysepc.malekal.com/en/software/avast/
    source_party: third-party
  paths:
  - value: 'C:\Program Files\Avast Software\Avast\'
    role: 2026-observed consumer Avast Antivirus installation folder.
    source: https://analysepc.malekal.com/en/software/avast/
    source_party: third-party
  - value: 'C:\Program Files\Avast Software\Suite\'
    role: 2026-observed Avast suite installation folder; distinguish package edition by installed product inventory.
    source: https://analysepc.malekal.com/en/software/avast/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: com.avast.daemon
      role: Avast Antivirus Mac daemon detected by Lynis; Avast One component scope needs local package confirmation.
      source: https://github.com/CISOfy/lynis/blob/master/include/tests_malware
      source_party: third-party
    paths:
    - value: /Applications/Avast.app/Contents/Backend/services/com.avast.daemon
      role: Exact Avast Mac daemon image path from a 2024 dynamic analysis; current 16.x path should be confirmed on host.
      source: https://tria.ge/240805-drxzfszajh/behavioral2
      source_party: third-party
      detect: false
recent_research:
- title: CVE-2025-7010 — shared Gen Digital antivirus scanner denial of service
  url: https://opencve.alliance.unm.edu/cve/CVE-2025-7010
  published_utc: '2026-06-12'
  scope_note: Imported CNA record explicitly lists Avast Antivirus and Avast One before virus definitions VPS 25021208.
- title: Norton, Avast, and AVG local privilege escalation via link following in Data Shredder
  url: https://nvd.nist.gov/vuln/detail/CVE-2026-6064
  published_utc: '2026-10-28'
  scope_note: CNA record names Avast Antivirus on Windows before 26.5.10933; Avast One is not explicitly named.
---

# Avast Antivirus and Avast One

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:avast:antivirus:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Avast%20Antivirus). Maps Avast Antivirus only; Avast One suite modules require named-product review.

## Application brief

[Avast support](https://support.avast.com/article/activate-avast-one-multi-device/) says Avast One installs Avast Antivirus by default and can add VPN, Cleanup, Driver Updater, BreachGuard and other privacy services depending on platform and subscription. Free Antivirus and Premium Security are consumer antivirus editions, with Premium adding features such as firewall. An installed antivirus engine can therefore be present under several subscription names. Avast Business Antivirus is a separate managed product and is excluded from this card's edition assessment.

## Endpoint footprint

**Windows:** [Avast's product-scoped troubleshooting guide](https://support.avast.com/en-ww/article/56/) identifies `AvastSvc.exe` as its Antivirus service and `AvastUI.exe` as the interface, with `afwServ.exe` only for Premium Security and `avast.setup` only during setup/update. A [2026 independent endpoint inventory](https://analysepc.malekal.com/en/software/avast/) observes `AvastSvc.exe` and `aswEngSrv.exe` in `C:\Program Files\Avast Software\Avast\`, and `aswEngSrv.exe` in `C:\Program Files\Avast Software\Suite\`. These service and folder combinations are presence leads; an image name alone is easy to spoof. The suite folder does not prove which Avast One services are licensed or active.

**macOS:** [Avast system requirements](https://support.avast.com/avast/en/us/home/current/solutions/system-requirements?option=mac) list separate Mac editions. The [current Lynis malware scanner inventory](https://github.com/CISOfy/lynis/blob/master/include/tests_malware) checks the running `com.avast.daemon` process as an Avast Mac presence lead. A [2024 dynamic analysis](https://tria.ge/240805-drxzfszajh/behavioral2) observed its executable at `/Applications/Avast.app/Contents/Backend/services/com.avast.daemon`; that path is context-only until confirmed in current 16.x installs. [Avast's permissions guide](https://support.avast.com/article/227/) covers system extension and Full Disk Access configuration. Check the installed package before attributing a daemon hit specifically to Avast One.

## Operating system support

**Windows:** Free Antivirus/Premium Security 26.x and Avast One 26.x. **macOS:** Free Antivirus/Premium Security 16.x and Avast One 26.x. **Android/iOS:** Avast One mobile editions, with separate packages. The [vendor's current requirements table](https://support.avast.com/avast/en/us/home/current/solutions/system-requirements?option=mac) supplies the edition-specific versions. The Linux label in a scanner CVE record is not evidence of a retail Linux edition.

## Network telemetry

The [vendor requirements](https://support.avast.com/avast/en/us/home/current/solutions/system-requirements?option=mac) require Internet access for download, activation, application updates, and virus definitions. Avast One's optional VPN, identity, and other services add their own traffic. No destination hostname was verified as unique to the installed antivirus engine, so this brief has no network IOC. Correlate outbound connections with a verified Avast service path, signed file, module and tenant/account context.

## Signing certificates

The [2026 endpoint inventory](https://analysepc.malekal.com/en/software/avast/) lists an observed Windows publisher `CN=Gen Digital Inc., O=Gen Digital Inc., S=Arizona, C=US`. An [older AvastSvc.exe sample](https://www.freefixer.com/library/file/AvastSvc.exe-307202/) was signed by **Avast Software s.r.o.**. This is a documented publisher transition across file versions, not two current certificates. No current serial, expiry and SHA-256 certificate fingerprint were confirmed; inspect the observed file signature locally before writing a signer allowlist.

## Company and iconography

[Avast's company page](https://www.avast.com/en-us/about) dates the brand's founding to **1988 in Prague, then Czechoslovakia (now Czech Republic)** and identifies Avast as part of Gen. [Gen's company announcement](https://newsroom.gendigital.com/2022-11-07-Introducing-Gen-The-Company-to-Power-Digital-Freedom) identifies Norton, Avast, AVG and others as brands in the group. Avast's official product pages use the orange Avast wordmark and mark; source the current art from the vendor rather than treating a file icon as a signing guarantee.

## Analyst notes

The same Gen Digital engine may appear under Avast One, Free, or Premium packaging. Use installed-product inventory to identify the edition, then verify protection status, service registration, exclusions, and signatures. `AvastSvc.exe` observed in a writable directory or alongside unexpected DLLs warrants investigation; a benign signer by itself cannot prove the loaded modules are benign.

## TPRM intake considerations

**Potential risk:** deep file and browser inspection, extension/DNS privileges on macOS, cloud sample submission, VPN routing, identity monitoring, and account-linked multi-device visibility. **Intake evidence:** obtain the exact package and plan, legal contracting entity, permissions granted, telemetry/sample handling, data location and retention, subprocessors, MFA and account recovery, update controls, administrative access, exception policy, incident notification, and offboarding. Verify whether optional VPN and identity products are deployed before assessing their data flows.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T15:34:47Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-6064](https://nvd.nist.gov/vuln/detail/CVE-2026-6064) | 2026-10-28 | Windows Avast Antivirus Data Shredder link-following flaw can enable local privilege escalation before 26.5.10933. | 7.3 (v3.1, HIGH) |
| [CVE-2025-7010](https://nvd.nist.gov/vuln/detail/CVE-2025-7010) | 2026-06-12 | Malformed PDF can cause stack overflow and scanner denial of service before virus definitions VPS 25021208. | 5.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [CVE-2025-7010 — shared Gen Digital antivirus scanner denial of service](https://opencve.alliance.unm.edu/cve/CVE-2025-7010) — 2026-06-12 UTC; CNA record names Antivirus and One.
- [Norton, Avast, and AVG local privilege escalation via link following in Data Shredder](https://nvd.nist.gov/vuln/detail/CVE-2026-6064) — 2026-10-28 UTC; Windows Avast Antivirus only in the named product scope.

## Sources

- [Avast One product installation and included apps](https://support.avast.com/article/activate-avast-one-multi-device/) (First Party)
- [Avast OS and edition requirements](https://support.avast.com/avast/en/us/home/current/solutions/system-requirements?option=mac) (First Party)
- [Avast Windows processes](https://support.avast.com/en-ww/article/56/) (First Party)
- [Avast Windows observations in 2026](https://analysepc.malekal.com/en/software/avast/) (Third Party)
- [Lynis Avast Mac daemon check](https://github.com/CISOfy/lynis/blob/master/include/tests_malware) (Third Party)
- [Avast Mac daemon image path, 2024](https://tria.ge/240805-drxzfszajh/behavioral2) (Third Party)
- [AV-Comparatives July–October 2026 test](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) (Third Party; tested Avast One)
