---
title: Palo Alto Networks Cortex XDR Agent
slug: palo-alto-cortex-xdr
category: endpoint-security
summary: Cortex XDR endpoint agent for prevention, event collection, investigation, and response.
vendor: Palo Alto Networks
website: https://www.paloaltonetworks.com/cortex/cortex-xdr
updated: '2026-12-10'
updated_utc: '2026-12-10T15:40:12Z'
supported_os:
- name: Windows
  scope: Cortex XDR Agent for Windows, including physical and supported virtual endpoints.
  source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-Compatibility-Matrix/Where-can-I-install-the-Cortex-XDR-agent?contentId=gQEp8Uvw5x~F35~fbPNSiw
  source_party: first-party
- name: macOS
  scope: Cortex XDR Agent for macOS with system extensions and MDM permissions.
  source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/9.0/Cortex-XDR-Agent-Administrator-Guide/Install-the-Cortex-XDR-Agent-Using-JAMF?contentId=FsdjpZSqQ3PV5Py1rRDHOA
  source_party: first-party
- name: Linux
  scope: Cortex XDR Agent for supported Linux kernels and distributions.
  source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/7.9/Cortex-XDR-Agent-Administrator-Guide/Troubleshooting-Resources-for-Linux
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: cyserver.exe
    role: Windows Cortex XDR reporting service process named in Palo Alto Networks support guidance.
    source: https://knowledgebase.paloaltonetworks.com/KCSArticleDetail?id=kA14u000000g1CaCAI
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\Palo Alto Networks\Traps\
    role: Observed Cortex XDR Windows agent directory; legacy Traps naming persists in Cortex XDR packages.
    source: https://live.paloaltonetworks.com/t5/cortex-xdr-discussions/lsa-protection-and-antimalware-dll-loading/m-p/1000697/highlight/true
    source_party: third-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: pmd
      role: Cortex XDR daemon requiring Full Disk Access in the vendor JAMF configuration.
      source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/9.0/Cortex-XDR-Agent-Administrator-Guide/Install-the-Cortex-XDR-Agent-Using-JAMF?contentId=FsdjpZSqQ3PV5Py1rRDHOA
      source_party: first-party
      detect: true
    paths:
    - value: /Library/Application Support/PaloAltoNetworks/Traps/bin/pmd
      role: Vendor-documented macOS Cortex XDR daemon path.
      source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/9.0/Cortex-XDR-Agent-Administrator-Guide/Install-the-Cortex-XDR-Agent-Using-JAMF?contentId=FsdjpZSqQ3PV5Py1rRDHOA
      source_party: first-party
      detect: true
  Linux:
    processes:
    - value: pmd
      role: Linux Cortex XDR privileged service in vendor agent troubleshooting table.
      source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/7.9/Cortex-XDR-Agent-Administrator-Guide/Troubleshooting-Resources-for-Linux
      source_party: first-party
      detect: true
    - value: dypd
      role: Linux Cortex XDR helper, kernel-dependent; vendor also documents dypdng.
      source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/7.9/Cortex-XDR-Agent-Administrator-Guide/Troubleshooting-Resources-for-Linux
      source_party: first-party
      detect: true
    - value: dypdng
      role: Alternative Linux Cortex XDR helper depending on kernel version.
      source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/7.9/Cortex-XDR-Agent-Administrator-Guide/Troubleshooting-Resources-for-Linux
      source_party: first-party
      detect: true
    paths:
    - value: /opt/traps/bin/pmd
      role: Vendor-documented Linux Cortex XDR service binary.
      source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/7.9/Cortex-XDR-Agent-Administrator-Guide/Troubleshooting-Resources-for-Linux
      source_party: first-party
      detect: true
    - value: /opt/traps/bin/dypd
      role: Vendor-documented Linux helper path.
      source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/7.9/Cortex-XDR-Agent-Administrator-Guide/Troubleshooting-Resources-for-Linux
      source_party: first-party
      detect: true
    - value: /opt/traps/bin/dypdng
      role: Vendor-documented alternative Linux helper path.
      source: https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/7.9/Cortex-XDR-Agent-Administrator-Guide/Troubleshooting-Resources-for-Linux
      source_party: first-party
      detect: true
recent_research: []
---

# Palo Alto Networks Cortex XDR Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:paloaltonetworks:cortex_xdr_agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cortex%20XDR%20Agent). Cortex XDR Agent family; NVD also records edition-specific content-update and Critical Environment entries, which require separate version/edition checks.

## Application brief

[Cortex XDR Agent](https://www.paloaltonetworks.com/cortex/cortex-xdr) supplies endpoint event collection, prevention, and response for the Cortex XDR platform. Agent behavior depends on licensed capabilities, policy, content updates, and the operating-system build. The [vendor compatibility matrix](https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-Compatibility-Matrix/Where-can-I-install-the-Cortex-XDR-agent?contentId=gQEp8Uvw5x~F35~fbPNSiw) covers Windows, macOS, and Linux, while the deployment instructions show different host components on each. Palo Alto Networks appeared in the [2026 AV-Comparatives EPR test](https://av-comparatives.org/endpoint-prevention-response-epr-test-2026/).

## Endpoint footprint

Palo Alto Networks [support guidance](https://knowledgebase.paloaltonetworks.com/KCSArticleDetail?id=kA14u000000g1CaCAI) names the Windows `cyserver.exe` process. A [product-specific Cortex XDR support discussion](https://live.paloaltonetworks.com/t5/cortex-xdr-discussions/lsa-protection-and-antimalware-dll-loading/m-p/1000697/highlight/true) places an installed 8.6 agent under `C:\Program Files\Palo Alto Networks\Traps\`; the inherited `Traps` path is expected and is not evidence of a separate app.

The [vendor JAMF procedure](https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/9.0/Cortex-XDR-Agent-Administrator-Guide/Install-the-Cortex-XDR-Agent-Using-JAMF?contentId=FsdjpZSqQ3PV5Py1rRDHOA) identifies macOS daemon `pmd` at `/Library/Application Support/PaloAltoNetworks/Traps/bin/pmd`. It also records Apple Team ID `PXPZ95SK77` and Cortex system-extension bundle IDs; use these as macOS identity context, not as a Windows certificate. The [vendor Linux troubleshooting table](https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/7.9/Cortex-XDR-Agent-Administrator-Guide/Troubleshooting-Resources-for-Linux) names root service `/opt/traps/bin/pmd` and kernel-dependent helpers `/opt/traps/bin/dypd` or `/opt/traps/bin/dypdng`. These paths are from agent 7.9 documentation; verify the installed release.

Reviewed 2026-12-10T15:40:12Z UTC. The names are specific to the Cortex XDR endpoint agent but version and licensing affect loaded components.

## Network telemetry

The reviewed compatibility and troubleshooting documents do not establish one universal Cortex XDR cloud hostname. Tenant regions, proxy settings, and broker routing affect egress. Correlate `cyserver.exe` or `pmd` traffic with the tenant's approved management endpoints, current vendor allowlist, agent check-in status, and proxy logs. A Palo Alto domain alone is not product presence.

## Signing certificates

The macOS [MDM code requirement](https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/9.0/Cortex-XDR-Agent-Administrator-Guide/Install-the-Cortex-XDR-Agent-Using-JAMF?contentId=FsdjpZSqQ3PV5Py1rRDHOA) verifies Apple Team ID **PXPZ95SK77**. Historical Traps samples had other signers, so they are not promoted as current Cortex XDR Windows signer names. No current Windows leaf serial and SHA-256 fingerprint were verified. Inspect the deployed executable's trust chain and package signature.

## Company and iconography

The [Palo Alto Networks company history](https://www.paloaltonetworks.com/cyberpedia/palo-alto-networks-global-identity-operations-faq) says the company was founded in **2005** and is headquartered in **Santa Clara, United States**. Cortex XDR uses Palo Alto Networks/Cortex visual identity on the [current product site](https://www.paloaltonetworks.com/cortex/cortex-xdr); that page is the reference for approved iconography. Confirm the contracting and data-hosting entities separately.

## Analyst notes

Do not attribute a lone `pmd` process to Cortex without its full path, package owner, and signer or Team ID. Check installed agent version, `cyserver.exe` service registration, loaded Linux helpers, and tenant affiliation. Investigate protection-disabled states separately from mere agent installation.

## TPRM intake considerations

**Potential risk.** The agent can observe host activity, prevent execution, and support remote investigative or response actions. macOS system-extension and Full Disk Access permissions broaden local visibility; Linux kernel compatibility affects coverage.

**Questions and evidence to request.** Obtain the licensed agent capabilities, supported version/OS matrix, region and retention of endpoint telemetry, file/sample collection rules, endpoint isolation and live-response approval, administrator RBAC/MFA and audit logs, content-update rollout process, exclusions, tamper protection, and offboarding evidence.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:40:12Z. The six-month CPE-specific NVD query was not completed; a product keyword query returned no in-window results but cannot establish a zero count for all agent editions. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No agent-specific vulnerability or malware-research article published in the six-month window passed product-scope review. Broader Palo Alto Networks gateway and cloud incidents are intentionally excluded.
