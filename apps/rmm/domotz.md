---
title: Domotz
slug: domotz
summary: Network monitoring collector that discovers site devices and enables remote troubleshooting through Domotz
  Cloud.
vendor: Domotz Inc.
website: https://www.domotz.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:13Z'
supported_os:
- name: Windows
  scope: Domotz Collector installs on a Windows host to monitor its local network.
  source: https://help.domotz.com/onboarding-guides/domotz-installation-windows-os/
  source_party: first-party
- name: Linux
  scope: Collector supports Linux, Debian, Ubuntu and Raspberry Pi deployments; exact package image path is not
    established here.
  source: https://help.domotz.com/onboarding-guides/how-to-get-started-with-domotz/
  source_party: first-party
- name: macOS
  scope: Domotz desktop application is a management console; a native macOS Collector is not established.
  source: https://help.domotz.com/tips-tricks/how-to-download-and-install-the-domotz-desktop-app/
  source_party: first-party
indicators:
  binaries:
  - value: domotz.exe
    role: Windows Collector image listed in the LOLRMM source inventory.
    source: https://lolrmm.io/tools/domotz/
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\Domotz\
    role: Default Windows Collector installation directory.
    source: https://help.domotz.com/onboarding-guides/domotz-installation-windows-os/
    source_party: first-party
  domains:
  - value: api-us-east-1-cell-1.domotz.com
    role: North America Collector API connectivity on TCP 443.
    source: https://help.domotz.com/tips-tricks/unblock-outgoing-connections-on-firewall/
    source_party: first-party
  - value: api-eu-west-1-cell-1.domotz.com
    role: Rest-of-world Collector API connectivity on TCP 443.
    source: https://help.domotz.com/tips-tricks/unblock-outgoing-connections-on-firewall/
    source_party: first-party
  - value: messaging-us-east-1-cell-1.domotz.com
    role: North America Collector messaging/remote control on TCP 5671.
    source: https://help.domotz.com/tips-tricks/unblock-outgoing-connections-on-firewall/
    source_party: first-party
  - value: messaging-eu-west-1-cell-1.domotz.com
    role: Rest-of-world Collector messaging/remote control on TCP 5671.
    source: https://help.domotz.com/tips-tricks/unblock-outgoing-connections-on-firewall/
    source_party: first-party
  - value: portal.domotz.com
    role: Shared portal used by browsers as well as Collector provisioning; context only.
    source: https://help.domotz.com/tips-tricks/unblock-outgoing-connections-on-firewall/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
platform_indicators:
  Linux:
    processes: []
    paths: []
  macOS:
    processes: []
    paths: []
windows_process_path_guard: true
---

# Domotz

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Domotz). The NVD API rate-limited this product query, so an exact CPE and product CVE count could not be established.

## Application brief

Domotz deploys one Collector per monitored network rather than a resident agent on every discovered device. The Collector scans local assets, receives cloud instructions and can initiate remote troubleshooting connections. A Windows or Linux Collector is an application-presence lead for site monitoring; a macOS desktop app is a separate operator console.

## Operating system support

Windows and Linux are documented Collector platforms. The vendor offers a macOS desktop console but did not establish a native macOS Collector in the reviewed guide. Linux package process and path remain unverified, so this card emits no Linux process rule.

## Endpoint footprint

The vendor states that the Windows Collector defaults to C:\Program Files (x86)\Domotz. LOLRMM lists domotz.exe among Windows filenames, but the full resident image path and signed build should be confirmed on a deployed host. No per-discovered-device agent is implied by a Collector finding.

The reviewed macOS Collector documentation does not establish a stable process name or executable path, so this brief has no Mac process hunt. Linux collector support likewise lacks a verified local image path here.

## Network telemetry

The vendor firewall guide names region-specific API hosts on TCP 443 and messaging hosts on TCP 5671. Remote SSH gateway addresses under domotz.co may use a broad high-port range and require customer-context review. Portal traffic is ambiguous because an administrator may simply browse the cloud console. Match network events with the Collector process and the customer site assignment.

## Signing certificates

LOLRMM lists Domotz Inc. as a signer on sampled files; it also lists OpenVPN Inc. for a bundled component. Neither name is a universal current Collector certificate. The deployed Windows image should be checked for its actual signer and issuer.

## Company and iconography

Domotz Inc. says it was founded in 2015 and is headquartered in Utah, with offices in Pisa and Dublin. The vendor brand book defines a navy lowercase domotz wordmark and a standalone stylized d symbol. Its U.S. company and international engineering footprint should be treated separately in intake.

## Analyst notes

A Collector install can be a legitimate network-operations deployment, but it has reach across the local segment and can broker remote connections. Review who enrolled it, which site it scans, enabled remote-access modules, cloud account roles and tunnel sessions; do not attribute the Collector to every discovered device.

## TPRM intake considerations

Ask for site-level deployment and network-scan scope, customer data inventory, relay geographies, administrator MFA and role separation, remote tunnel approval and logs, credential handling for SNMP/SSH/WinRM, collector update/signing controls, incident reporting, subcontractors, retention and exit process. Verify that collector removal also revokes associated cloud site access and stored monitoring credentials.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware research article published in the past six months was verified in this review. Vendor release notes describe features, but are not evidence of abuse.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [Domotz Collector onboarding](https://help.domotz.com/onboarding-guides/how-to-get-started-with-domotz/) (First Party)
- [Windows Collector installation path](https://help.domotz.com/onboarding-guides/domotz-installation-windows-os/) (First Party)
- [Domotz firewall and destination guide](https://help.domotz.com/tips-tricks/unblock-outgoing-connections-on-firewall/) (First Party)
- [Domotz macOS desktop app guide](https://help.domotz.com/tips-tricks/how-to-download-and-install-the-domotz-desktop-app/) (First Party)
- [Domotz company facts](https://www.domotz.com/about.php) (First Party)
- [Domotz brand guide](https://www.domotz.com/about/domotz-brand-guidelines-2025.pdf) (First Party)
- [LOLRMM Domotz record](https://lolrmm.io/tools/domotz/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
