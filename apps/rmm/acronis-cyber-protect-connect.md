---
title: Acronis Cyber Protect Connect
slug: acronis-cyber-protect-connect
vendor: Acronis
website: https://www.acronis.com/en/support/documentation/CyberProtectConnect/index.html
summary: Remote desktop and monitoring platform formerly based on Remotix, with managed agents for Windows, macOS,
  and Linux.
category: rmm
supported_os:
- name: Windows
  scope: Managed agent, technician client, and optional Quick Assist; release notes cover Windows desktop and Server.
  source: https://dl.acronis.com/u/cyber-protect-connect/rn/1.1/en-US/AcronisCyberProtectConnect_relnotes.htm
  source_party: first-party
- name: macOS
  scope: Managed agent and technician client; macOS privacy permissions govern screen control and file access.
  source: https://dl.acronis.com/u/cyber-protect-connect/rn/1.1/en-US/AcronisCyberProtectConnect_relnotes.htm
  source_party: first-party
- name: Linux
  scope: Managed agent and technician client on listed distributions; vendor guide documents the acroniscpcagent
    daemon and CLI.
  source: https://dl.acronis.com/u/cyber-protect-connect/rn/1.1/en-US/AcronisCyberProtectConnect_relnotes.htm
  source_party: first-party
indicators:
  binaries:
  - value: AcronisCyberProtectConnectAgent.exe
    role: Windows managed-agent user interface; also observed under legacy Remotix Agent directory
    source: https://www.processchecker.com/file/AcronisCyberProtectConnectAgent.exe.html
    source_party: third-party
    detect: true
  - value: AcronisCyberProtectConnectAgentService.exe
    role: Windows persistent managed-agent service
    source: https://processchecker.com/file/AcronisCyberProtectConnectAgentService.exe.html
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\Acronis Cyber Protect Connect Agent\
    role: Observed Windows installation directory for the named agent
    source: https://www.advanceduninstaller.com/Acronis-Cyber-Protect-Connect-Agent-3412f15d7d96efce1c79ec52708b327f-application.htm
    source_party: third-party
    detect: true
  - value: C:\Program Files\Remotix Agent\
    role: Legacy-branded Windows agent directory; version-scoped context
    source: https://www.processchecker.com/file/AcronisCyberProtectConnectAgent.exe.html
    source_party: third-party
    detect: false
  domains:
  - value: gw.remotix.com
    role: Vendor-documented gateway used by Cyber Protect Connect and its agent; confirm tenant and connection role
    source: https://care.acronis.com/s/article/70116-Acronis-Cyber-Protect-Connect-Ports?language=en_US
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
updated: '2026-12-08'
updated_utc: '2026-12-08T22:01:14Z'
platform_indicators:
  macOS:
    processes:
    - value: Acronis Cyber Protect Connect Agent
      role: macOS agent executable observed in process report
      source: https://forum.c-command.com/uploads/short-url/cz4ifLNcj3j0nxnXS7lcKVxxpJz.pdf#page=118
      source_party: third-party
      detect: true
    - value: ACPCAgentService
      role: macOS helper named in vendor Full Disk Access instructions
      source: https://dl.managed-protection.com/u/pdf/CyberProtectConnect_userguide_en-US.pdf#page=16
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Acronis Cyber Protect Connect Agent.app/Contents/MacOS/Acronis Cyber Protect Connect
        Agent
      role: Observed macOS agent executable path
      source: https://forum.c-command.com/uploads/short-url/cz4ifLNcj3j0nxnXS7lcKVxxpJz.pdf#page=118
      source_party: third-party
      detect: true
    - value: /Library/LaunchDaemons/com.nulana.rxagentmac.daemon.plist
      role: Legacy Remotix launch daemon in product-specific uninstallation guide
      source: https://support.askadam.io/hc/en-us/articles/360003359151-Uninstall-Acronis-Cyber-Protect-Connect-Agent
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: acroniscpcagent
      role: Vendor-documented Linux agent service and CLI
      source: https://dl.managed-protection.com/u/pdf/CyberProtectConnect_userguide_en-US.pdf#page=70
      source_party: first-party
      detect: true
    paths: []
---

# Acronis Cyber Protect Connect

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Acronis%20Cyber%20Protect%20Connect). No exact NVD CPE for the standalone Cyber Protect Connect/Remotix remote-access agent was established; Acronis Cyber Protect backup-platform CPEs are excluded.

## Application brief

Acronis Cyber Protect Connect is the remote-access product formerly associated with Remotix. The vendor describes a technician client, managed endpoint agent, web management console, and portable Quick Assist. The agent brokers remote desktop access and centralized workload settings; it is distinct from the Acronis Cyber Protect backup/security agent. [Release notes](https://dl.acronis.com/u/cyber-protect-connect/rn/1.1/en-US/AcronisCyberProtectConnect_relnotes.htm). Acronis announced end of sales and mainstream support on 1 July 2026, with extended support ending 31 December 2026. [Lifecycle notice](https://care.acronis.com/s/article/Acronis-Cyber-Protect-Connect-End-of-Life?language=en_US).

## Endpoint footprint

On Windows, the managed agent runs `AcronisCyberProtectConnectAgent.exe` and `AcronisCyberProtectConnectAgentService.exe` from `C:\Program Files\Acronis Cyber Protect Connect Agent\` in observed installations; earlier Remotix-branded builds used `C:\Program Files\Remotix Agent\`. On macOS, an independent process report locates `Acronis Cyber Protect Connect Agent` under `/Applications/Acronis Cyber Protect Connect Agent.app/Contents/MacOS/`. A vendor screenshot names `ACPCAgentService`, but its exact current on-disk path remains unverified. On Linux, the vendor documents the `acroniscpcagent` service and CLI; its distribution-specific absolute path remains a research gap.

## Operating system support

- **Windows:** Managed agent, technician client, and optional Quick Assist; release notes cover Windows desktop and Server. ([source](https://dl.acronis.com/u/cyber-protect-connect/rn/1.1/en-US/AcronisCyberProtectConnect_relnotes.htm); first-party).
- **macOS:** Managed agent and technician client; macOS privacy permissions govern screen control and file access. ([source](https://dl.acronis.com/u/cyber-protect-connect/rn/1.1/en-US/AcronisCyberProtectConnect_relnotes.htm); first-party).
- **Linux:** Managed agent and technician client on listed distributions; vendor guide documents the acroniscpcagent daemon and CLI. ([source](https://dl.acronis.com/u/cyber-protect-connect/rn/1.1/en-US/AcronisCyberProtectConnect_relnotes.htm); first-party).

## Network telemetry

Acronis documents agent/client outbound TCP 443 to the `gw.remotix.com` gateway, with tunnel attempts on ports 9021, 80, and 443. Treat the gateway as contextual network telemetry because legitimate tenant configuration and service migration can vary. Link a network hit to the agent process and approved management identity. [Port reference](https://care.acronis.com/s/article/70116-Acronis-Cyber-Protect-Connect-Ports?language=en_US).

## Signing certificates

No current leaf code-signing certificate or reliable product-specific signer observation was established for these exact binaries. The Windows installer metadata identifies Acronis International GmbH as publisher, which is not itself a certificate verification. Collect signed sample metadata from the installed release.

## Company and iconography

Acronis was founded in 2003 and later returned its international headquarters to Singapore, according to its [corporate announcement](https://www.acronis.com/en/pr/2017/acronis-celebrates-three-years-of-returning-the-international-hq-to-singapore-and-the-global-success-of-newly-released-products/). The [product documentation](https://www.acronis.com/en/support/documentation/CyberProtectConnect/index.html) provides the Cyber Protect Connect name and branding; older Remotix package and launch-daemon names reflect product lineage rather than a separate current publisher.

## Analyst notes

These indicators are application-presence leads. Confirm complete executable path, installed version, source package, signer, management owner, and an approved support record before attributing authorized use. An indicator hit alone does not prove a successful remote session or malicious intent.

## TPRM intake considerations

This agent can deliver unattended access, remote input, clipboard, and file access. Require an inventory of enrolled Windows, macOS, and Linux hosts; tenant ownership; technician MFA; screen-control permissions; session recording; geographic gateway routing; and agent removal. The announced 2026 end-of-support date makes migration and revocation plans immediate intake items. Distinguish standalone Connect licensing from Acronis Cyber Protect platform support.

**Intake evidence requests**

- Show the installer or package, exact version, publisher, signer, and update chain.
- Document remote-access consent, role permissions, MFA, and session audit retention.
- List endpoint data collected, transfer endpoints, residency, and deletion procedures.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:01:14Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or malware research published in the six months from 2026-06-08 through 2026-12-08 UTC was verified. The published lifecycle notice is a support-risk source, not an abuse report.

## Credits and sources

- [https://dl.acronis.com/u/cyber-protect-connect/rn/1.1/en-US/AcronisCyberProtectConnect_relnotes.htm](https://dl.acronis.com/u/cyber-protect-connect/rn/1.1/en-US/AcronisCyberProtectConnect_relnotes.htm) (First party)
- [https://dl.managed-protection.com/u/pdf/CyberProtectConnect_userguide_en-US.pdf#page=70](https://dl.managed-protection.com/u/pdf/CyberProtectConnect_userguide_en-US.pdf#page=70) (First party)
- [https://dl.managed-protection.com/u/pdf/CyberProtectConnect_userguide_en-US.pdf#page=16](https://dl.managed-protection.com/u/pdf/CyberProtectConnect_userguide_en-US.pdf#page=16) (First party)
- [https://care.acronis.com/s/article/70116-Acronis-Cyber-Protect-Connect-Ports?language=en_US](https://care.acronis.com/s/article/70116-Acronis-Cyber-Protect-Connect-Ports?language=en_US) (First party)
- [https://care.acronis.com/s/article/Acronis-Cyber-Protect-Connect-End-of-Life?language=en_US](https://care.acronis.com/s/article/Acronis-Cyber-Protect-Connect-End-of-Life?language=en_US) (First party)
- [https://www.processchecker.com/file/AcronisCyberProtectConnectAgent.exe.html](https://www.processchecker.com/file/AcronisCyberProtectConnectAgent.exe.html) (Third party)
- [https://processchecker.com/file/AcronisCyberProtectConnectAgentService.exe.html](https://processchecker.com/file/AcronisCyberProtectConnectAgentService.exe.html) (Third party)
- [https://www.advanceduninstaller.com/Acronis-Cyber-Protect-Connect-Agent-3412f15d7d96efce1c79ec52708b327f-application.htm](https://www.advanceduninstaller.com/Acronis-Cyber-Protect-Connect-Agent-3412f15d7d96efce1c79ec52708b327f-application.htm) (Third party)
- [https://forum.c-command.com/uploads/short-url/cz4ifLNcj3j0nxnXS7lcKVxxpJz.pdf#page=118](https://forum.c-command.com/uploads/short-url/cz4ifLNcj3j0nxnXS7lcKVxxpJz.pdf#page=118) (Third party)
- [https://support.askadam.io/hc/en-us/articles/360003359151-Uninstall-Acronis-Cyber-Protect-Connect-Agent](https://support.askadam.io/hc/en-us/articles/360003359151-Uninstall-Acronis-Cyber-Protect-Connect-Agent) (Third party)
- [https://www.acronis.com/en/pr/2017/acronis-celebrates-three-years-of-returning-the-international-hq-to-singapore-and-the-global-success-of-newly-released-products/](https://www.acronis.com/en/pr/2017/acronis-celebrates-three-years-of-returning-the-international-hq-to-singapore-and-the-global-success-of-newly-released-products/) (First party)
- [https://lolrmm.io/tools/acronis-cyber-protect-remotix/](https://lolrmm.io/tools/acronis-cyber-protect-remotix/) (Third party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Acronis%20Cyber%20Protect%20Connect](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Acronis%20Cyber%20Protect%20Connect) (Third party)
