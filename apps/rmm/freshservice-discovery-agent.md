---
title: Freshservice Discovery Agent
slug: freshservice-discovery-agent
category: rmm
summary: Windows inventory agent for Freshservice asset discovery, with a separate network-scanning Probe component.
vendor: Freshworks Inc.
website: https://www.freshworks.com/freshservice/
supported_os:
- name: Windows
  scope: Freshservice inventory Discovery Agent; optional Windows-only network Probe is a separate component.
  source: https://support.freshservice.com/support/solutions/articles/200393-freshservice-discovery-agent
  source_party: first-party
- name: macOS
  scope: Freshservice Discovery Agent with launch daemon scan trigger; no Probe.
  source: https://support.freshservice.com/support/solutions/articles/200393-freshservice-discovery-agent
  source_party: first-party
- name: Linux
  scope: Freshservice Discovery Agent with cron scan trigger; no Probe.
  source: https://support.freshservice.com/support/solutions/articles/200393-freshservice-discovery-agent
  source_party: first-party
indicators:
  binaries:
  - value: FSAgentService.exe
    role: Discovery Agent LocalSystem service; Windows installation.
    source: https://processchecker.com/file/FSAgentService.exe.html
    source_party: third-party
  - value: FSAgentAutoUpdate.exe
    role: Discovery Agent updater in reviewed MSI; use with service/path context.
    source: https://lolrmm.io/tools/freshservice/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Freshdesk\Freshservice Discovery Agent\bin\FSAgentService.exe
    role: Observed Windows agent service image in independent process inventory.
    source: https://processchecker.com/file/FSAgentService.exe.html
    source_party: third-party
  - value: C:\Program Files (x86)\Freshworks\FreshServiceProbe\bin\Freshservice.DiscoveryProbe.ScanService.exe
    role: Separate Discovery Probe scanner; context only.
    source: https://lolrmm.io/tools/freshservice/
    source_party: third-party
    detect: false
  - value: C:\Program Files (x86)\Freshworks\Freshservice Discovery Agent
    role: Current vendor-documented Windows root; exact version image path not established.
    source: https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working
    source_party: first-party
    detect: false
  domains:
  - value: fstools.freshservice.com
    role: Agent download/update infrastructure; context only, not verified as resident agent destination.
    source: https://lolrmm.io/tools/freshservice/
    source_party: third-party
    detect: false
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
platform_indicators:
  macOS:
    paths:
    - value: /Library/Freshservice-Agent/Freshservice-Discovery-Agent/
      role: Vendor documented macOS agent install directory; context only.
      source: https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/freshservice.agent.daemon.plist
      role: Vendor documented macOS scan daemon; context only.
      source: https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working
      source_party: first-party
      detect: false
  Linux:
    paths:
    - value: /usr/local/sbin/Freshservice/Discovery-Agent/
      role: Vendor documented Linux agent install directory; context only.
      source: https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working
      source_party: first-party
      detect: false
    - value: /etc/cron.d/FSAgentCron
      role: Vendor documented Linux scan trigger; context only.
      source: https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working
      source_party: first-party
      detect: false
---

# Freshservice Discovery Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Freshservice%20Discovery%20Agent). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

Freshservice is a cloud IT service-management platform. Its Discovery Agent runs on managed Windows, macOS and Linux hosts to send inventory to a Freshservice tenant. The optional Discovery Probe is a separate Windows component for network discovery and can use WMI, SSH and SNMP; those probe executables should not be mistaken for the resident per-device agent. [Freshworks Inc.](https://www.freshworks.com/freshservice/) publishes the product; [LOLRMM](https://lolrmm.io/tools/freshservice/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `FSAgentService.exe` — Discovery Agent LocalSystem service; Windows installation. ([third party](https://processchecker.com/file/FSAgentService.exe.html))
- `FSAgentAutoUpdate.exe` — Discovery Agent updater in reviewed MSI; use with service/path context. ([third party](https://lolrmm.io/tools/freshservice/))

**Windows folders and paths**

- `C:\Program Files (x86)\Freshworks\Freshservice Discovery Agent` — Current vendor-documented Windows installation root; exact service image in that layout was not established. ([first party](https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working))
- `C:\Program Files (x86)\Freshdesk\Freshservice Discovery Agent\bin\FSAgentService.exe` — Observed Windows agent service image in independent process inventory. ([third party](https://processchecker.com/file/FSAgentService.exe.html))
- `C:\Program Files (x86)\Freshworks\FreshServiceProbe\bin\Freshservice.DiscoveryProbe.ScanService.exe` — Separate Discovery Probe scanner; context only. ([third party](https://lolrmm.io/tools/freshservice/))

**macOS evidence**

- `/Library/Freshservice-Agent/Freshservice-Discovery-Agent/` — Vendor documented agent install directory; no exact resident process name established. ([first party](https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working))
- `/Library/LaunchDaemons/freshservice.agent.daemon.plist` — Vendor documented scan daemon. ([first party](https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working))

**Linux evidence**

- `/usr/local/sbin/Freshservice/Discovery-Agent/` — Vendor documented agent install directory; no exact resident process name established. ([first party](https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working))
- `/etc/cron.d/FSAgentCron` — Vendor documented scan trigger. ([first party](https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working))

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

The agent checks in to the customer Freshservice tenant and LOLRMM records fstools.freshservice.com for agent downloads; that hostname is context only, not a generated network detection. The Probe may connect internally to Windows WMI/SMB, SSH and SNMP targets. Attribute those internal scans to the Probe only when its service image and approved scan scope agree.

**Reviewed hostname leads**

- `fstools.freshservice.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/freshservice/))

## Signing certificates

A reviewed source reports the signer name **Freshworks Inc** for a product sample ([source](https://lolrmm.io/tools/freshservice/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

Freshworks traces its company launch to Chennai, India in October 2010. Freshservice is a Freshworks product; some older agent paths retain the earlier Freshdesk brand. The official Freshservice page supplies current green Freshworks/Freshservice visual identity.

## Analyst notes

Do not infer compromise from FSAgentService.exe alone. Verify the installed service, tenant URL, MSI signer, expected inventory schedule and whether a Probe is deployed. A Probe on the wrong host has broader network reach than the individual agent.

## TPRM intake considerations

Request the collected asset fields, software inventory and user data scope, Probe credentials and network ranges, encryption, tenant MFA/SSO, role separation, deployment and update method, log retention, subprocessors, incident notification and agent/probe decommissioning.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [Vendor agent architecture and paths](https://support.freshservice.com/support/solutions/articles/50000009811-discovery-agent-architecture-and-working) (first party)
- [LOLRMM Freshservice Discovery Agent record](https://lolrmm.io/tools/freshservice/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Freshservice Discovery Agent](https://support.freshservice.com/support/solutions/articles/200393-freshservice-discovery-agent) (first party)
- [Freshworks founding story](https://www.freshworks.com/theworks/company-news/freshworks-golden-birthday-13/) (first party)
- [Process inventory](https://processchecker.com/file/FSAgentService.exe.html) (third party)
