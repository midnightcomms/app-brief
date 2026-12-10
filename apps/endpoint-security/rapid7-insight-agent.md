---
title: Rapid7 Insight Agent
slug: rapid7-insight-agent
category: endpoint-security
summary: Cloud-connected agent for Rapid7 vulnerability, detection, and automation products.
vendor: Rapid7
website: https://www.rapid7.com/products/insight-agent/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:11:22Z'
supported_os:
- name: Windows
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://docs.rapid7.com/insight-agent/operating-system/
- name: macOS
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://docs.rapid7.com/insight-agent/operating-system/
- name: Linux
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://docs.rapid7.com/insight-agent/operating-system/
indicators:
  binaries:
  - value: ir_agent.exe
    role: Windows application process
    source: https://docs.rapid7.com/insight-agent/data-collected/
  - value: rapid7_agent_core.exe
    role: Windows application process
    source: https://docs.rapid7.com/insight-agent/data-collected/
  paths:
  - value: C:\Program Files\Rapid7\Insight Agent\
    role: Documented Windows application directory
    source: https://docs.rapid7.com/insight-agent/agent-controls/
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ir_agent
      role: Rapid7 Insight Agent macOS executable used for Full Disk Access policy
      source: https://docs.rapid7.com/insight-agent/mac-installation/
      source_party: first-party
    paths:
    - value: /opt/rapid7/ir_agent/ir_agent
      role: Vendor-documented macOS agent executable for MDM Full Disk Access configuration
      source: https://docs.rapid7.com/insight-agent/mac-installation/
      source_party: first-party
  Linux:
    processes:
    - value: ir_agent
      role: Linux Insight Agent service process in the publisher's systemd status example
      source: https://docs.rapid7.com/insight-agent/agent-controls/
      source_party: first-party
    - value: rapid7_endpoint_broker
      role: Versioned Linux endpoint broker component; context only because package modules differ
      source: https://docs.rapid7.com/insight-agent/agent-controls/
      source_party: first-party
      detect: false
    paths:
    - value: /opt/rapid7/ir_agent/ir_agent
      role: Exact Linux service executable in the publisher's systemd status example
      source: https://docs.rapid7.com/insight-agent/agent-controls/
      source_party: first-party
    - value: /opt/rapid7/ir_agent/components/insight_agent/
      role: Versioned Linux component directory, context for installed release and modules
      source: https://docs.rapid7.com/insight-agent/linux-installation/
      source_party: first-party
      detect: false
recent_research: []
---

# Rapid7 Insight Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:rapid7:insight_agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Rapid7+Insight+Agent). The reviewed family is Rapid7 Insight Agent; other Insight platform products are excluded.

## Application brief

[Rapid7 Insight Agent](https://www.rapid7.com/products/insight-agent/) is cloud-connected agent for Rapid7 vulnerability, detection, and automation products. Its components collect host data used by InsightVM and detection products, depending on enabled services. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `ir_agent.exe`, `rapid7_agent_core.exe` on Windows. [Review the source](https://docs.rapid7.com/insight-agent/data-collected/) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\Rapid7\Insight Agent\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, Rapid7's [agent installation guide](https://docs.rapid7.com/insight-agent/mac-installation/) names `ir_agent` and gives `/opt/rapid7/ir_agent/ir_agent` as the executable path for an MDM Full Disk Access rule. This is the documented package installation path; confirm an alternate location when the deployment differs. The same guide identifies `ESService` as a separate process for endpoint event monitoring, but its executable path was not established here and is not used as an indicator.

On Linux, the publisher's [agent-control guide](https://docs.rapid7.com/insight-agent/agent-controls/) shows `ir_agent.service` running `/opt/rapid7/ir_agent/ir_agent` and versioned endpoint broker and Insight Agent child processes. The generated Linux process and path hunts use the stable bootstrap image; the versioned module directory is context only. Check the actual process tree, installed package version, component health, and Insight Platform connection to determine which Rapid7 capabilities are active.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Rapid7** brand. The [official product site](https://www.rapid7.com/products/insight-agent/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Module scope and telemetry content vary by license; verify tenant permissions and data retention. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Asset inventory, process data, vulnerability evidence, and security events. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
