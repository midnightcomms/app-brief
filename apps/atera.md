---
title: Atera
slug: atera
category: rmm
summary: RMM and IT service platform with a Windows AteraAgent and documented agent API hosts.
vendor: Atera
website: https://www.atera.com/
updated: '2026-12-05'
indicators:
  binaries:
    - value: AteraAgent.exe
      role: Windows endpoint agent
      source: https://support.atera.com/hc/en-us/articles/215955967-Troubleshoot-Atera-s-Windows-agent
  paths:
    - value: C:\Program Files\ATERA Networks\AteraAgent\
      role: Windows agent install directory
      source: https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs
  domains:
    - value: agent-api.atera.com
      role: Agent API
      source: https://support.atera.com/hc/en-us/articles/360015461139-Firewall-settings-for-Atera-s-integrations
    - value: agent-api-v2.atera.com
      role: Agent API
      source: https://support.atera.com/hc/en-us/articles/360015461139-Firewall-settings-for-Atera-s-integrations
---

# Atera

## Application brief

Atera combines remote monitoring and management with help desk and service automation functions. The Windows agent reports to Atera's cloud service and can support technician actions. Its presence should be reconciled with the organization's approved deployment list.

## Endpoint footprint

[Atera's Windows troubleshooting guide](https://support.atera.com/hc/en-us/articles/215955967-Troubleshoot-Atera-s-Windows-agent) identifies `AteraAgent.exe`. Its [allowlisting guidance](https://support.atera.com/hc/en-us/articles/18093055354524-Whitelist-Atera-in-your-antivirus-and-other-security-programs) identifies `C:\Program Files\ATERA Networks\AteraAgent\`. Custom deployments or product updates may alter paths, so use process and path hunts together.

## Network telemetry

Atera's [firewall requirements](https://support.atera.com/hc/en-us/articles/360015461139-Firewall-settings-for-Atera-s-integrations) list `agent-api.atera.com` and `agent-api-v2.atera.com`, with HTTPS and MQTT related connectivity. The generated KQL links those hosts to the agent filename. Shared cloud addresses, proxies, and missing `RemoteUrl` values can affect results.

## Signing certificates

Vendor documentation lists certificate download URLs but does not establish a stable Windows signer subject for this profile. Use the included signing inspection hunt to retrieve observed signer, issuer, trust, and serial values from Defender, then verify the binary and tenant context.

## Company and iconography

Atera publishes the platform under the Atera brand. A [company certification](https://www.atera.com/app/uploads/2023/06/Atera-ISO-Certifications.pdf) names Atera Networks Ltd. in Tel Aviv, Israel. The [official website](https://www.atera.com/) is the source for its current logo and product presentation. No icon asset is republished here, avoiding stale or mislicensed branding.

## Analyst notes

Check whether the device is in an approved tenant, who installed the agent, and whether remote sessions align with an authorized support ticket. Presence by itself does not establish misuse.
