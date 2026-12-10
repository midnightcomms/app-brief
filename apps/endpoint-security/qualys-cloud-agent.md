---
title: Qualys Cloud Agent
slug: qualys-cloud-agent
category: endpoint-security
summary: Asset and vulnerability assessment agent that reports endpoint state to Qualys.
vendor: Qualys
website: https://www.qualys.com/cloud-agent/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:11:22Z'
supported_os:
- name: Windows
  scope: Cloud agent; feature and version support follow the linked vendor requirements.
  source: https://docs.qualys.com/en/vmdr/getting-started-guide/about_vmdr/installing_cloud_agents.htm
- name: macOS
  scope: Cloud agent; feature and version support follow the linked vendor requirements.
  source: https://docs.qualys.com/en/vmdr/getting-started-guide/about_vmdr/installing_cloud_agents.htm
- name: Linux
  scope: Cloud agent; feature and version support follow the linked vendor requirements.
  source: https://docs.qualys.com/en/vmdr/getting-started-guide/about_vmdr/installing_cloud_agents.htm
- name: AIX
  scope: Cloud agent; feature and version support follow the linked vendor requirements.
  source: https://docs.qualys.com/en/vmdr/getting-started-guide/about_vmdr/installing_cloud_agents.htm
indicators:
  binaries:
  - value: QualysAgent.exe
    role: Windows application process
    source: https://docs.qualys.com/en/ca/install-guide/windows/configuration/configure_exclusions.htm
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: qualys-cloud-agent
      role: Qualys Cloud Agent macOS daemon named in the vendor's agent 1.7+ guide
      source: https://docs.qualys.com/en/ca/latest/mergedProjects/macos-install-guide/anti-virus_and_hips/anti-virus_and_hips.htm
      source_party: first-party
    paths:
    - value: /Applications/QualysCloudAgent.app/Contents/MacOS/
      role: Installed macOS agent program directory; exact daemon image path is not specified by this source, so
        this directory is context only
      source: https://docs.qualys.com/en/ca/latest/mergedProjects/macos-install-guide/anti-virus_and_hips/anti-virus_and_hips.htm
      source_party: first-party
      detect: false
    - value: /Applications/QualysCloudAgent.app/Contents/MacOS/qualys-cloud-agent.sh
      role: Configuration and activation script, not the long-running daemon
      source: https://docs.qualys.com/en/ca/install-guide/macos/installation/installation_steps.htm
      source_party: first-party
      detect: false
    - value: /Library/Application Support/QualysCloudAgent/Data/
      role: Agent data and manifest directory in macOS agent 1.7+; context only
      source: https://docs.qualys.com/en/ca/latest/mergedProjects/macos-install-guide/anti-virus_and_hips/anti-virus_and_hips.htm
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: qualys-cloud-agent
      role: Publisher-documented Linux Cloud Agent daemon process
      source: https://www.qualys.com/docs/qualys-cloud-agent-linux-install-guide.pdf#page=19
      source_party: first-party
    paths:
    - value: /usr/local/qualys/cloud-agent/bin/
      role: Product-specific Linux agent binary directory in the official install guide; verify the observed executable
        name
      source: https://www.qualys.com/docs/qualys-cloud-agent-linux-install-guide.pdf#page=19
      source_party: first-party
    - value: /etc/qualys/cloud-agent/
      role: Linux agent configuration directory; context only
      source: https://www.qualys.com/docs/qualys-cloud-agent-linux-install-guide.pdf#page=19
      source_party: first-party
      detect: false
recent_research: []
---

# Qualys Cloud Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:qualys:cloud_agent:*:*:*:*:*:*:*:*`, `cpe:2.3:a:qualys:cloud_agent_for_linux:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Qualys+Cloud+Agent). The reviewed NVD application family identifies Qualys Cloud Agent; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Qualys Cloud Agent](https://www.qualys.com/cloud-agent/) is asset and vulnerability assessment agent that reports endpoint state to Qualys. The Windows agent collects inventory and vulnerability data according to enabled modules. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `QualysAgent.exe` on Windows. [Review the source](https://docs.qualys.com/en/ca/install-guide/windows/configuration/configure_exclusions.htm) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

For macOS agent 1.7 and later, the [vendor exclusion guide](https://docs.qualys.com/en/ca/latest/mergedProjects/macos-install-guide/anti-virus_and_hips/anti-virus_and_hips.htm) names the daemon `qualys-cloud-agent` and lists the `/Applications/QualysCloudAgent.app/Contents/MacOS/` program directory and `/Library/Application Support/QualysCloudAgent/Data/` data directory. The [installation guide](https://docs.qualys.com/en/ca/install-guide/macos/installation/installation_steps.htm) names `qualys-cloud-agent.sh` as an activation script. None of these sources gives an exact full path for the daemon image, so the generated macOS hunt uses the daemon name; the directories and script remain context only. Older 1.5 and 1.6 agents place Data and Config inside the app bundle.

For Linux, Qualys's [Cloud Agent installation guide](https://www.qualys.com/docs/qualys-cloud-agent-linux-install-guide.pdf#page=19) names the `qualys-cloud-agent` daemon and the `/usr/local/qualys/cloud-agent/bin/` program directory. The generated Linux searches use the daemon name and product-specific binary directory, with the observed image and package owner checked together. The related `/etc/qualys/cloud-agent/` configuration directory is context only. An installed daemon still needs valid activation, subscription, and cloud check-in before it proves assessment coverage.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

No macOS agent signer or complete certificate identity was established from the reviewed sources.

## Company and iconography

The product is published under the **Qualys** brand. The [official product site](https://www.qualys.com/cloud-agent/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Asset visibility, scan scope, and transfer of software inventory should align with data classification. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Device inventory, software versions, vulnerability findings, and host identifiers. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
