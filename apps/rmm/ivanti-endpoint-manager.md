---
title: Ivanti Endpoint Manager (LANDesk)
slug: ivanti-endpoint-manager
summary: Unified endpoint management platform descended from LANDesk Management Suite, with deployable Windows,
  macOS and Linux agents.
vendor: Ivanti, Inc.
website: https://www.ivanti.com/products/endpoint-manager
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:54:16Z'
supported_os:
- name: Windows
  scope: Endpoint Manager agent and optional remote-control component; Windows endpoint binary and path are documented
    by Ivanti.
  source: https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/swd-r-custom-scripts.htm
  source_party: first-party
- name: macOS
  scope: Endpoint Manager Mac agent; vendor documentation identifies a Mac inventory scanner and its installed path.
  source: https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/mac-t-execute-managed-scripts.htm
  source_party: first-party
- name: Linux
  scope: Vendor agent configuration supports managed Linux devices; current Linux process and installed directory
    were not established in the reviewed documentation.
  source: https://help.ivanti.com/ld/help/en_US/LDMS/11.0/Windows/client-t-create-agent-config.htm
  source_party: first-party
indicators:
  binaries:
  - value: sdclient.exe
    role: Windows agent software distribution client in the documented LDClient directory.
    source: https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/swd-r-custom-scripts.htm
    source_party: first-party
  - value: ldiscn32.exe
    role: Windows Endpoint Manager inventory scanner; run on demand and not necessarily resident.
    source: https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/inv-c-invscan-overview.htm
    source_party: first-party
    detect: false
  - value: issuser.exe
    role: Historical LANDesk Instant Support remote-control client, not the post-2021.1 WebSocket engine.
    source: https://www.file.net/process/issuser.exe.html
    source_party: third-party
    detect: false
  - value: LANDeskPortalManager.exe
    role: LOLRMM-listed historical portal component without a version-specific path.
    source: https://lolrmm.io/tools/landesk/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\LANDesk\LDClient\sdclient.exe
    role: Ivanti-documented Windows distribution client path.
    source: https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/swd-r-custom-scripts.htm
    source_party: first-party
  - value: C:\Program Files (x86)\LANDesk\LDClient\issuser.exe
    role: Observed historical LANDesk remote-control client path; not universal for current releases.
    source: https://www.file.net/process/issuser.exe.html
    source_party: third-party
    detect: false
  - value: C:\Program Files\LANDesk\ManagementSuite\
    role: Documented Windows core-server default tree, not an endpoint agent path.
    source: https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/setup-t-running-setup.htm
    source_party: first-party
    detect: false
  domains:
  - value: ivanti.com
    role: Public publisher website and downloads; not an EPM session destination.
    source: https://www.ivanti.com/products/endpoint-manager
    source_party: first-party
    detect: false
  - value: ivanticloud.com
    role: Broad Ivanti cloud family noted by LOLRMM; not specific to an Endpoint Manager deployment.
    source: https://lolrmm.io/tools/landesk/
    source_party: third-party
    detect: false
  certificates: []
recent_research:
- title: Ivanti Releases Critical Security Update for Endpoint Manager
  url: https://digital.nhs.uk/cyber-alerts/2026/cc-4890
  published_utc: '2026-11-11'
  scope_note: NHS alert covers Endpoint Manager Core CVE-2026-121653 and Agent CVE-2026-18128; not Endpoint Manager
    Mobile.
- title: Vulnerability Summary for the Week of August 10, 2026
  url: https://content.govdelivery.com/accounts/USDHSCISA/bulletins/4255a55
  published_utc: '2026-08-11'
  scope_note: CISA bulletin includes Endpoint Manager Agent and Core CVEs; the summary is vulnerability disclosure,
    not evidence of exploitation.
platform_indicators:
  macOS:
    processes:
    - value: ldscan
      role: macOS agent inventory scanner invoked from the LANDesk bin tree; on-demand component.
      source: https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/mac-t-execute-managed-scripts.htm
      source_party: first-party
    paths:
    - value: /Library/Application Support/LANDesk/bin/ldscan
      role: Vendor-documented Mac inventory scanner path.
      source: https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/mac-t-execute-managed-scripts.htm
      source_party: first-party
    - value: /Library/Application Support/LANDesk/sdcache/
      role: Mac software distribution cache; supporting evidence rather than installation proof.
      source: https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/mac-t-execute-managed-scripts.htm
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths: []
windows_process_path_guard: true
---

# Ivanti Endpoint Manager (LANDesk)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ivanti%20Endpoint%20Manager). An exact NVD CPE mapping could not be confirmed because the NVD CPE API was unavailable during this review. The CVE rows below are a minimum product-mention set for Endpoint Manager, excluding Endpoint Manager Mobile (EPMM), Neurons and Cloud Services Appliance.

## Application brief

Ivanti Endpoint Manager (EPM) provides discovery, inventory, software distribution, patching, remote control and policy-driven administration from a customer-operated core. Ivanti explicitly identifies LANDESK Management Suite as the predecessor of EPM. The documented Windows endpoint software-distribution client is sdclient.exe under LDClient. Mac management uses a separate agent with an ldscan inventory scanner. The current remote-control engine uses an authenticated WebSocket viewer: core authentication precedes a direct connection between viewer and endpoint. These capabilities must be assessed at the deployed version and policy, not inferred from a publisher domain alone.

## Operating system support

Ivanti documents Windows, Macintosh and Linux agent configurations. Its current product page lists Windows, macOS and Linux management capabilities. This review has exact Windows and Mac agent executable paths, while a current Linux runtime binary/path remains a gap; no Linux-specific detection is generated. Endpoint Manager Mobile is a separate mobile-device-management product and its CVEs are excluded.

## Endpoint footprint

The Windows LDClient tree contains sdclient.exe, a distribution client, and an on-demand ldiscn32.exe inventory scanner. A historical issuser.exe remote-control process can appear under LANDesk\LDClient in older deployments but is not proof of the current WebSocket engine. The vendor Mac script example runs /Library/Application Support/LANDesk/bin/ldscan and names /Library/Application Support/LANDesk/sdcache as the download cache. The core-server ManagementSuite tree is listed as context and must not be mistaken for a managed endpoint installation. Validate package version, service ImagePath, and installation role.

## Network telemetry

Managed devices connect to a configured core name, IP address or FQDN, possibly through a management gateway. There is no universal Endpoint Manager agent domain to place in a precise DNS rule. For remote control, the browser viewer first authenticates with the core and then communicates directly with the remote device. Correlate the endpoint process with the customer core, configured gateway, scheduled task and operator session. Ivanti public and broad cloud domains are context-only.

## Signing certificates

LOLRMM does not establish a product-specific current EPM leaf certificate for the LDClient executables. The separate LOLRMM Ivanti Remote Control record lists Ivanti, Inc. signers, but its identity and package version cannot safely be assigned to EPM as a universal signer. Verify Authenticode, original filename, issuer, timestamp and package version locally.

## Company and iconography

LANDesk began as LANSystems in 1985 and was folded into Ivanti when LANDESK and HEAT Software combined in January 2017. Ivanti identifies its corporate headquarters in South Jordan, Utah, United States. The product uses Ivanti branding; older agents and paths retain LANDesk names. The official product artwork depicts managed devices and the Ivanti wordmark, while legacy LANDesk branding may remain on older packages.

## Analyst notes

Presence of LDClient is a strong management lead; a remote-control incident requires session, task and operator evidence. Separate EPM from EPMM and Ivanti Neurons in inventory and vulnerability matching. Inventory version is especially important: Core and Agent issues disclosed in August and November 2026 affect releases before SU7 or SU8. Distinguish the on-demand scanner from persistent services and check whether the core server is reachable from untrusted networks.

## TPRM intake considerations

Request the EPM edition and support lifecycle, core/gateway architecture, administrator MFA, role separation, approval for remote control and scripts, recording and audit retention, Windows/Mac/Linux agent version matrix, server and endpoint encryption, package signing, patch rollout SLA, backup and recovery, data residency, vendor/subprocessor access and offboarding. Require evidence of the 2024 SU8 security update for exposed cores and agents, and test revocation of core trust and endpoint agents at contract exit.

## CVEs published in the past six months

**Verified NVD product mentions: at least 5.** These CVEs were published from 2026-06-05 through 2026-12-05 UTC and mention this product explicitly; checked 2026-12-05T22:59:43Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-18128](https://nvd.nist.gov/vuln/detail/CVE-2026-18128) | 2026-11-10 | Cleartext transport in the Agent before 2024 SU8 permits a network man-in-the-middle to read or alter HTTP traffic. | 6.8 (v3.1, MEDIUM) |
| [CVE-2026-121653](https://nvd.nist.gov/vuln/detail/CVE-2026-121653) | 2026-11-10 | SQL injection in the Core before 2024 SU8 permits unauthenticated remote code execution. | 9.8 (v3.1, CRITICAL) |
| [CVE-2026-18129](https://nvd.nist.gov/vuln/detail/CVE-2026-18129) | 2026-08-11 | Core transport weakness before 2024 SU7 can expose external SQL connection credentials to a network man-in-the-middle. | 8.1 (v3.1, HIGH) |
| [CVE-2026-18127](https://nvd.nist.gov/vuln/detail/CVE-2026-18127) | 2026-08-11 | Core filename control before 2024 SU7 allows an authenticated remote attacker to write to a configured session-recording S3 bucket. | 7.7 (v3.1, HIGH) |
| [CVE-2026-18125](https://nvd.nist.gov/vuln/detail/CVE-2026-18125) | 2026-08-11 | Out-of-bounds read in the Agent before 2024 SU7 permits remote unauthenticated service crash. | 7.5 (v3.1, HIGH) |

## Threat intelligence and security research

[NHS England, “Ivanti Releases Critical Security Update for Endpoint Manager”](https://digital.nhs.uk/cyber-alerts/2026/cc-4890) (11 November 2026) describes the Core SQL-injection risk and Agent traffic issue. [CISA, “Vulnerability Summary for the Week of August 10, 2026”](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/4255a55) lists earlier EPM Agent and Core flaws. These are EPM disclosures; neither source proves compromise of a particular tenant.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [LOLRMM LANDesk record](https://lolrmm.io/tools/landesk/) (Third Party)
- [Ivanti LANDESK history and EPM identity](https://www.ivanti.com/company/history/landesk) (First Party)
- [Ivanti Endpoint Manager product and platform coverage](https://www.ivanti.com/products/endpoint-manager) (First Party)
- [Ivanti Windows distribution-client path](https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/swd-r-custom-scripts.htm) (First Party)
- [Ivanti Windows inventory-scanner name](https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/inv-c-invscan-overview.htm) (First Party)
- [Ivanti macOS scanner and cache paths](https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/mac-t-execute-managed-scripts.htm) (First Party)
- [Ivanti Linux agent configuration](https://help.ivanti.com/ld/help/en_US/LDMS/11.0/Windows/client-t-create-agent-config.htm) (First Party)
- [Ivanti remote-control architecture](https://help.ivanti.com/ld/help/en_US/LDMS/10.0/Windows/rc-c-2018-overview.htm) (First Party)
- [Ivanti core connectivity and configured address](https://help.ivanti.com/ld/help/en_US/LDMS/11.0/Windows/agent-h-client-connectivity.htm) (First Party)
- [Ivanti corporate headquarters](https://www.ivanti.com/company/contacts) (First Party)
- [Historical issuser.exe installation tree](https://www.file.net/process/issuser.exe.html) (Third Party)
- [NHS EPM November advisory](https://digital.nhs.uk/cyber-alerts/2026/cc-4890) (Third Party)
- [CISA August EPM vulnerability bulletin](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/4255a55) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
