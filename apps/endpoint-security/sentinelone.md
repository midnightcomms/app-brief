---
title: SentinelOne Singularity Endpoint
slug: sentinelone
category: endpoint-security
summary: Endpoint protection and response platform with cloud-managed prevention and investigation.
vendor: SentinelOne
website: https://www.sentinelone.com/platform/singularity-endpoint/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:10:24Z'
supported_os:
- name: Windows
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://www.sentinelone.com/faq/
- name: macOS
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://www.sentinelone.com/faq/
- name: Linux
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://www.sentinelone.com/faq/
indicators:
  binaries:
  - value: SentinelAgent.exe
    role: Windows application process
    source: https://developers.cloudflare.com/cloudflare-one/reusable-components/posture-checks/client-checks/sentinel-one/
  paths:
  - value: C:\Program Files\SentinelOne\
    role: Documented Windows application directory
    source: https://developers.cloudflare.com/cloudflare-one/reusable-components/posture-checks/client-checks/sentinel-one/
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: SentinelAgent
      role: SentinelOne macOS agent process listed in product-specific third-party exclusions; package and version
        dependent
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
    - value: sentineld
      role: SentinelOne macOS sensor daemon listed in product-specific third-party exclusions
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
    - value: sentineld_helper
      role: SentinelOne macOS helper listed in product-specific third-party exclusions
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
    - value: sentineld_shell
      role: SentinelOne macOS shell component listed in product-specific third-party exclusions
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
    paths:
    - value: /Library/Sentinel/sentinel-agent.bundle/Contents/MacOS/sentineld
      role: macOS sensor component selected from this bundle directory in SentinelOne deployment guidance
      source: https://elphasecurehelp.zendesk.com/hc/en-us/articles/6325969273887-Install-SentinelOne-on-macOS
      source_party: third-party
    - value: /Library/Sentinel/sentinel-agent.bundle/Contents/MacOS/sentineld_helper
      role: macOS helper selected from this bundle directory in SentinelOne deployment guidance
      source: https://elphasecurehelp.zendesk.com/hc/en-us/articles/6325969273887-Install-SentinelOne-on-macOS
      source_party: third-party
    - value: /Library/Sentinel/sentinel-agent.bundle/Contents/MacOS/sentineld_shell
      role: macOS shell component selected from this bundle directory in SentinelOne deployment guidance
      source: https://elphasecurehelp.zendesk.com/hc/en-us/articles/6325969273887-Install-SentinelOne-on-macOS
      source_party: third-party
    - value: /Library/Sentinel/sentinel-agent.bundle/Contents/MacOS/
      role: SentinelOne macOS sensor bundle directory containing agent components; context only, not a full executable
        path
      source: https://elphasecurehelp.zendesk.com/hc/en-us/articles/6325969273887-Install-SentinelOne-on-macOS
      source_party: third-party
      detect: false
    - value: /usr/local/bin/sentinelctl
      role: SentinelOne macOS administration CLI reported by deployment documentation; not the resident sensor
      source: https://help.swif.ai/en/articles/10630376-install-uninstall-sentinelone-agent-macos-windows
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: sentinelone-agent
      role: Linux SentinelOne agent image named in a product-specific SAP audit record; verify installed version
        and console enrollment
      source: https://userapps.support.sap.com/sap/support/knowledge/en/3778182
      source_party: third-party
    - value: sentinelctl
      role: Linux management CLI for agent association and status; not a resident sensor
      source: https://support.guardz.com/en/articles/10088053-sentinelone-installation-linux
      source_party: third-party
      detect: false
    paths:
    - value: /opt/sentinelone/bin/sentinelone-agent
      role: Exact Linux agent image recorded in SAP's SentinelOne product-specific audit example
      source: https://userapps.support.sap.com/sap/support/knowledge/en/3778182
      source_party: third-party
    - value: /opt/sentinelone/bin/sentinelctl
      role: Management CLI path in a current deployment guide; context only
      source: https://support.guardz.com/en/articles/10088053-sentinelone-installation-linux
      source_party: third-party
      detect: false
recent_research: []
---

# SentinelOne Singularity Endpoint

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SentinelOne+Singularity+Endpoint). No exact NVD CPE for the Singularity Endpoint agent was established from the reviewed product searches.

## Application brief

[SentinelOne Singularity Endpoint](https://www.sentinelone.com/platform/singularity-endpoint/) is endpoint protection and response platform with cloud-managed prevention and investigation. Its agent monitors host activity and can quarantine or remediate activity according to policy. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

[Fortinet's product-specific macOS exclusion list](https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902) names `SentinelAgent`, `sentineld`, `sentineld_helper`, and `sentineld_shell`. A separate [SentinelOne deployment guide from Elpha Secure](https://elphasecurehelp.zendesk.com/hc/en-us/articles/6325969273887-Install-SentinelOne-on-macOS) directs users to `/Library/Sentinel/sentinel-agent.bundle/Contents/MacOS/` and to select the latter three files from that directory for Full Disk Access. This establishes full image-path leads for those three components on the documented Mac packages; it does not establish a path for `SentinelAgent`. [Swif's deployment instructions](https://help.swif.ai/en/articles/10630376-install-uninstall-sentinelone-agent-macos-windows) also show `/usr/local/bin/sentinelctl` as an administration CLI, not the resident sensor. All three sources are third-party and scoped to observed SentinelOne macOS agent packages (reviewed 2026-12-06T21:15:27Z); validate bundle identity, agent version, signer, and actual image path before attribution.

On Linux, an [SAP product-specific audit example](https://userapps.support.sap.com/sap/support/knowledge/en/3778182) records the agent executable as `/opt/sentinelone/bin/sentinelone-agent`; a separate [deployment guide](https://support.guardz.com/en/articles/10088053-sentinelone-installation-linux) documents `/opt/sentinelone/bin/sentinelctl` for registration and status. The generated Linux process and path hunts use the agent image, while the CLI remains context only. The audit example describes one installed release and is third-party evidence; confirm the actual package path, service state, and SentinelOne console association on a live host.

The linked technical source identifies `SentinelAgent.exe` on Windows. [Review the source](https://developers.cloudflare.com/cloudflare-one/reusable-components/posture-checks/client-checks/sentinel-one/) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\SentinelOne\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **SentinelOne** brand. The [official product site](https://www.sentinelone.com/platform/singularity-endpoint/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Agent control, response permissions, tenant separation, and telemetry handling need review. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Endpoint telemetry, device identity, alerts, and investigation data. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
