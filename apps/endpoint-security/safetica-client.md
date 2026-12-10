---
title: Safetica Client
slug: safetica-client
category: endpoint-security
summary: Endpoint DLP and insider-risk client for Windows and macOS.
vendor: Safetica
website: https://www.safetica.com/
supported_os:
- name: Windows
  scope: Safetica Client 11.x service and content service.
  source: https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus
  source_party: first-party
- name: macOS
  scope: Safetica Client with background services; current Mac support.
  source: https://support.safetica.com/en/knowledge-base/macos-permissions-safetica-client
  source_party: first-party
indicators:
  binaries:
  - value: STCservice.exe
    role: Core Windows Safetica client service
    source: https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus
    source_party: first-party
  - value: STContentservice.exe
    role: Windows content service
    source: https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus
    source_party: first-party
  - value: STEventService.exe
    role: Windows event service
    source: https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Safetica\STCservice.exe
    role: Core Windows Safetica client service
    source: https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus
    source_party: first-party
  - value: C:\Program Files\Safetica\netcore\STContentservice.exe
    role: Windows content service
    source: https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus
    source_party: first-party
  - value: C:\Windows\SysWOW64\STEventService.exe
    role: Windows event service
    source: https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: STCService
      role: Mac core service
      source: https://support.safetica.com/en/knowledge-base/macos-permissions-safetica-client
      source_party: first-party
    - value: STContentService
      role: Mac content service
      source: https://support.safetica.com/en/knowledge-base/macos-permissions-safetica-client
      source_party: first-party
    - value: STFileMonitor
      role: Mac file monitor
      source: https://support.safetica.com/en/knowledge-base/macos-permissions-safetica-client
      source_party: first-party
      detect: false
    - value: STClassiTagger
      role: Mac classification service
      source: https://support.safetica.com/en/knowledge-base/macos-permissions-safetica-client
      source_party: first-party
      detect: false
    - value: STUserApp
      role: Mac user notification application
      source: https://support.safetica.com/en/knowledge-base/macos-permissions-safetica-client
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Application Support/Safetica/
      role: Mac client installation and update directory
      source: https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus
      source_party: first-party
      detect: false
recent_research:
- title: Safetica Client Mac update false-positive and signing guidance
  url: https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus
  published_utc: '2026-11-02'
  scope_note: Publisher explains a SentinelOne behavioral alert for notarized Mac client update packages; not a
    malware finding.
updated: '2026-12-10'
updated_utc: '2026-12-10T16:05:28Z'
---

# Safetica Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Safetica%20Client). No exact current Safetica Client CPE was verified in the reviewed dictionary. The directly named Windows driver CVE is kept separately and is limited to the affected versions.

## Application brief

Safetica Client applies endpoint data-loss and insider-risk policy to files, applications, removable media, and web activity. The reviewed Windows documentation separates the primary client, content service, and event service. The Mac client has named background services, but this review did not establish their full current executable paths.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\Safetica\STCservice.exe` | Core Windows Safetica client service | [vendor](https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus) |
| `C:\Program Files\Safetica\netcore\STContentservice.exe` | Windows content service | [vendor](https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus) |
| `C:\Windows\SysWOW64\STEventService.exe` | Windows event service (context only) | [vendor](https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Library/Application Support/Safetica/` | Mac client installation and update directory (context only) | [vendor](https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus) |

The [Mac permission guide](https://support.safetica.com/en/knowledge-base/macos-permissions-safetica-client) names `STCService`, `STContentService`, `STFileMonitor`, `STClassiTagger`, and `STUserApp`; it does not give their full executable paths. The first two are active process clues, while the others are contextual module evidence.

## Network telemetry

On-premises Safetica and cloud Safetica Platform use different management destinations. The publisher lists `*.safetica.com` as an allowlist context for on-prem communication and a separate platform URL list; this broad domain is not a reliable agent-presence indicator. Correlate service activity with the configured server and policy heartbeat.

## Signing certificates

The publisher gives the Mac installer chain as `Developer ID Installer: Safetica Technologies s.r.o (BY965YU8ZP)` and says the package is notarized. That is a package-signing identity, not a verified Windows executable certificate or full Mac binary fingerprint. Avoid signer-only Windows searches until a deployed image is checked.

## Company and iconography

A [Brno technology-region profile](https://brnotechregion.eu/en/news/velikani-kyberneticke-bezpecnosti) dates Safetica origins to 2007 in Czechia, while [Safetica itself](https://safetica.com/cs/o-spolecnosti-safetica) dates the branded product birth to 2011. The current publisher site supplies the present logo; the background service can run without a visible UI.

## Analyst notes

The vendor describes a November 2026 SentinelOne behavioral false positive on normal Mac update packages. Confirm the Apple Developer ID, notarization, path, and server-generated configuration before allowing a package. Do not use Apple `shove` or `backgroundtaskmanagementd` as Safetica process names. No Linux client is claimed.

## TPRM intake considerations

**Potential risk.** DLP can inspect sensitive file contents and user actions, while policy errors can block normal workflows. The Mac update path and Windows services require privileged deployment and trusted update channels.

**Questions and evidence to request.** Request collection fields, content retention and regional hosting, DLP exception approval, endpoint permissions, installer notarization and current Windows signer, update and anti-tamper controls, administrator MFA, SIEM integration, incident notice, and uninstall procedures.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T16:05:28Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-0828](https://nvd.nist.gov/vuln/detail/CVE-2026-0828) | 2026-06-26 | Windows ProcessMonitorDriver.sys IOCTL handling lets a local unprivileged user terminate protected processes in listed client versions. | 7.5 (v3.1, High) |

## Threat intelligence and security research

Product-specific security updates reviewed in the six-month window:

- [Safetica Client Mac update false-positive and signing guidance](https://support.safetica.com/en/knowledge-base/set-up-exceptions-for-safetica-client-in-antivirus) — 2026-11-02 UTC. Publisher explains a SentinelOne behavioral alert for notarized Mac client update packages; not a malware finding.
