---
title: Atera
slug: atera
category: rmm
summary: RMM and IT service platform with a Windows AteraAgent and documented agent API hosts.
vendor: Atera
website: https://www.atera.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:11:03Z'
supported_os:
  - name: Windows
    scope: "Atera agent on Windows 11 and Windows Server 2019, 2022, and 2025; older releases are unsupported."
    source: https://support.atera.com/hc/en-us/articles/10799709643804-Atera-agent-FAQ
  - name: macOS
    scope: "Atera agent on vendor-supported macOS releases; check the current installation matrix for version requirements."
    source: https://support.atera.com/hc/en-us/articles/10799709643804-Atera-agent-FAQ
  - name: Linux
    scope: "Atera agent on supported Linux distributions; check the current installation matrix for version requirements."
    source: https://support.atera.com/hc/en-us/articles/10799709643804-Atera-agent-FAQ
indicators:
  binaries:
    - value: AteraAgent.exe
      role: Windows endpoint agent
      source: https://support.atera.com/hc/en-us/articles/215955967-Troubleshoot-Atera-s-Windows-agent
  paths:
    - value: C:\Program Files\ATERA Networks\AteraAgent\
      role: Windows agent install directory
      source: https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs
    - value: C:\Program Files (x86)\ATERA Networks\AteraAgent\
      role: Alternate documented Windows agent directory
      detect: false
      source: https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs
    - value: C:\Windows\Temp\AteraUpgradeAgentPackage\
      role: Upgrade staging directory, not a persistent executable path
      detect: false
      source: https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs
  domains:
    - value: agent-api.atera.com
      role: Agent API
      source: https://support.atera.com/hc/en-us/articles/360015461139-Firewall-settings-for-Atera-s-integrations
    - value: agent-api-v2.atera.com
      role: Agent API
      source: https://support.atera.com/hc/en-us/articles/360015461139-Firewall-settings-for-Atera-s-integrations
  certificates:
    - subject: CN=Atera Networks Ltd, O=Atera Networks Ltd, L=Tel Aviv-Yafo, C=IL
      issuer: DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1
      serial: 09D3CBF84332886FF689B04BAF7F768C
      sha256: 9E1BEC8810871217689196B90D12B43E62DF343F2C8D886BF588F9D37A8D8D9A
      valid_to: '2026-01-22'
      source: https://support.atera.com/hc/article_attachments/21961996263964
    - subject: CN=Atera Networks Ltd, OU=R&D, O=Atera Networks Ltd, L=Tel Aviv-Yafo, C=IL
      issuer: DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1
      serial: 067F6047956624A7159961743D819493
      sha256: AE0332C3F49817B1E6229E4FAD24E8F661650AC20860179FE1309D3288EE39BF
      valid_to: '2024-03-16'
      source: https://support.atera.com/hc/article_attachments/21962027118748
    - subject: CN=Atera Networks Ltd, O=Atera Networks Ltd, L=Tel Aviv-Yafo, C=IL
      issuer: DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1
      serial: 0B7330A1FF4D39BDAED6A4EC574163B9
      sha256: 5FA8CCF0516816B7D6178B9B7C54D8D075F27F7BA2C83D7752218D4AB7FAA025
      valid_to: '2026-01-22'
      source: https://support.atera.com/hc/article_attachments/21962027120540
    - subject: CN=Atera Networks Ltd, OU=R&D, O=Atera Networks Ltd, L=Tel Aviv-Yafo, C=IL
      issuer: DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1
      serial: 0A28499978E5898DF40A238EB8A552E8
      sha256: F166BF0CC1FB75EA35DB8FB76143A4946A63FF5B1720F787B99014D4777D81D7
      valid_to: '2025-03-18'
      source: https://support.atera.com/hc/article_attachments/21961996265116
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Applications/AteraAgent.app
      role: macOS agent application bundle documented by Atera; context only because the native executable name is unverified
      source: https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs
      source_party: first-party
      detect: false
    - value: /Library/Application Support/com.atera.ateraagent
      role: macOS agent support-data directory; not a process image
      source: https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/com.atera.agent.plist
      role: macOS launch daemon property list; context only
      source: https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/com.atera.ateraagent.plist
      role: Alternate macOS launch daemon property list; context only
      source: https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs
      source_party: first-party
      detect: false
recent_research:
- title: Tenant Spray - Wider SaaS Supply Chain Targeting Beyond ConnectWise
  url: https://www.obsidiansecurity.com/incident-watch/wider-saas-supply-chain-targeting-beyond-connectwise
  published_utc: '2026-10-23'
  scope_note: Obsidian observed attempts using a valid Atera Microsoft 365 integration credential; attempts in its monitored
    tenants failed because the integration was absent. Atera said it contained the attack.
---

# Atera

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:atera:atera:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Atera). The reviewed NVD application family identifies Atera; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

Atera is a cloud RMM and service desk platform. Its [agent FAQ](https://support.atera.com/hc/en-us/articles/10799709643804-Atera-agent-FAQ) says the agent monitors availability, performance, and health; supports patching, automation, and reporting; requires administrative privileges; and runs as `SYSTEM` on Windows. Technicians can use remote registry, service, task, and command-line tools. Depending on configuration, the agent may install Splashtop or AnyDesk for remote access. These are meaningful endpoint control capabilities to review during vendor intake.

## Endpoint footprint

The [first-party allowlisting guide](https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs) documents the macOS `AteraAgent.app` bundle, support-data directory, and launch daemon property lists. These are installation context only: the source does not identify the bundle's native executable or a process name, so this brief does not generate a macOS process detection from them. The install location and available components can vary by agent release.

[Atera's Windows troubleshooting guide](https://support.atera.com/hc/en-us/articles/215955967-Troubleshoot-Atera-s-Windows-agent) identifies `AteraAgent.exe`. Its [allowlisting guidance](https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs) lists the 64-bit and x86 agent directories and a Windows temporary upgrade directory. The generated path hunt uses the principal installation directory; the other paths are shown in the inventory for context.

## Network telemetry

Atera's [firewall requirements](https://support.atera.com/hc/en-us/articles/360015461139-Firewall-settings-for-Atera-s-integrations) list `agent-api.atera.com` and `agent-api-v2.atera.com`, with HTTPS and MQTT related connectivity. The generated KQL links those hosts to the agent filename. Shared cloud addresses, proxies, and missing `RemoteUrl` values can affect results.

## Signing certificates

[Atera publishes four certificate files](https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs) for security product allowlisting. Their parsed subjects, serials, fingerprints, and expiration dates appear in the inventory below. All four are **expired as of this review date**, so they are historical evidence rather than a current signing allowlist. Use the signing KQL to inspect the certificate on an observed binary.

## Company and iconography

Atera publishes the platform under the Atera brand. A [company certification](https://www.atera.com/app/uploads/2023/06/Atera-ISO-Certifications.pdf) names Atera Networks Ltd. in Tel Aviv, Israel. The [official website](https://www.atera.com/) is the source for its current logo and product presentation. No icon asset is republished here, avoiding stale or mislicensed branding.

## Analyst notes

Check whether the device is in an approved tenant, who installed the agent, and whether remote sessions align with an authorized support ticket. Presence by itself does not establish misuse.

## TPRM intake considerations

**Potential risk.** The agent runs as `SYSTEM`, supports remote management actions, and may install a separate remote-control product. Atera says some technician actions are [not visible to the end user](https://support.atera.com/hc/en-us/articles/10799709643804-Atera-agent-FAQ). Compromise of a technician account or overly broad permissions could affect many managed endpoints. Treat this as an intake risk scenario, not a claim that a breach has occurred.

**Questions and evidence to request.**

- Which Atera tenant, device groups, and technician roles will be used? Require SSO/MFA, least privilege, approval for sensitive remote actions, and exportable audit logs; ask for evidence of each setting in the proposed tenant.
- Will Splashtop, AnyDesk, WinGet, AI features, or other add-ons be deployed? Map each added executable, subprocessor, data flow, and retention period before approval.
- What endpoint inventory, command output, ticket content, and personal data are sent to Atera? Identify region, retention, deletion, and incident notification commitments in the contract and DPA.
- Request the current SOC 2 report, scope, exceptions, pen test summary, business continuity evidence, and subprocessor list from [Atera's Trust Center](https://trust.atera.com/). Confirm the report covers the specific service and period being purchased.
- Define offboarding: disable technician access, terminate remote sessions, remove agents and add-ons, revoke integration tokens, and obtain data deletion confirmation.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Tenant Spray - Wider SaaS Supply Chain Targeting Beyond ConnectWise](https://www.obsidiansecurity.com/incident-watch/wider-saas-supply-chain-targeting-beyond-connectwise) — 2026-10-23 UTC. Obsidian observed attempts using a valid Atera Microsoft 365 integration credential; attempts in its monitored tenants failed because the integration was absent. Atera said it contained the attack.
