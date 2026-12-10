---
title: Code42 Incydr Endpoint Agent
slug: code42-incydr-endpoint-agent
category: endpoint-security
summary: Incydr insider-risk and data-exposure endpoint sensor, distinct from the Code42 backup client.
vendor: Code42
website: https://www.mimecast.com/products/data-protection/
supported_os:
- name: Windows
  scope: Insider risk agent installed as the Code42 Incydr Agent service.
  source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
  source_party: first-party
- name: macOS
  scope: Insider risk agent with a system extension and MDM permissions.
  source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
  source_party: first-party
- name: Linux
  scope: Insider risk agent packaged for Ubuntu and Red Hat families.
  source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666086324115-Install-the-insider-risk-agent
  source_party: first-party
indicators:
  binaries:
  - value: Code42-AAT.exe
    role: Windows insider-risk agent service image
    source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
    source_party: first-party
  paths:
  - value: C:\Program Files\Code42-AAT\
    role: Windows insider-risk agent application directory
    source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
    source_party: first-party
  - value: C:\ProgramData\Code42-AAT\
    role: Windows data and log directory; context only
    source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: Code42-AAT
      role: macOS insider-risk agent image
      source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
      source_party: first-party
    - value: com.code42.agent.extension
      role: macOS system extension executable
      source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
      source_party: first-party
    paths:
    - value: /Applications/Code42-AAT.app/Contents/MacOS/Code42-AAT
      role: macOS application image observed in Fortinet exclusion inventory
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
      detect: false
    - value: /Applications/Code42-AAT.app/
      role: Publisher-confirmed macOS application bundle
      source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
      source_party: first-party
    - value: /Library/Application Support/Code42-AAT/
      role: macOS data and logs; context only
      source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: code42-aat
      role: Linux insider-risk agent image
      source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666052578195-Incydr-agent-software-processes
      source_party: first-party
    paths:
    - value: /opt/code42-aat/bin/
      role: Publisher-confirmed Linux process directory
      source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666052578195-Incydr-agent-software-processes
      source_party: first-party
    - value: /var/opt/code42-aat/
      role: Linux data and logs; context only
      source: https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T15:44:34Z'
---

# Code42 Incydr Endpoint Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Code42%20Incydr). The older code42:code42 CPE describes the Code42/CrashPlan backup application, not the separate Code42-AAT insider-risk agent. No exact current Incydr endpoint agent CPE was established.

## Application brief

[Code42 Incydr](https://www.mimecast.com/products/data-protection/) uses this locally installed insider-risk agent to collect file-activity and exposure telemetry for Incydr policy and investigation workflows. [Mimecast's process inventory](https://mimecastsupport.zendesk.com/hc/en-us/articles/42666052578195-Incydr-agent-software-processes) explicitly separates the insider-risk agent from the Code42 backup agent; the latter has different names, directories, network requirements, and ownership history. This card describes only the `Code42-AAT` endpoint family.

## Endpoint footprint

On Windows the [publisher's file inventory](https://mimecastsupport.zendesk.com/hc/en-us/articles/42666099515411-File-and-folder-hierarchy) lists `Code42-AAT.exe` in `C:\Program Files\Code42-AAT\`; the service runs as System. The `C:\ProgramData\Code42-AAT\` tree holds data and logs and is context, not proof of an active agent. On macOS the publisher lists the `Code42-AAT` executable, the `com.code42.agent.extension` system extension, and the `/Applications/Code42-AAT.app/` bundle. [Fortinet's exclusion catalog](https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902) supplies the fuller `/Applications/Code42-AAT.app/Contents/MacOS/Code42-AAT` image path; confirm it against the deployed build. On Linux, the publisher identifies the `code42-aat` process in `/opt/code42-aat/bin/`. The exact Linux image path was not separately stated, so the directory is the path indicator.

## Network telemetry

The [insider-risk-agent firewall requirements](https://mimecastsupport.zendesk.com/hc/en-us/articles/42666067398931-IP-addresses-and-ports-used-by-Incydr) specify outbound HTTPS TCP 443 to an Incydr cloud hostname under `code42.com`. The actual tenant/region hostname is deployment-specific. The same page lists different backup-agent ports, including 4287, which are not attributed to this agent. Correlate the service process, configured deployment URL, tenant, TLS connection, and enrollment record before concluding a host is managed by Incydr; no wildcard domain is emitted as a fixed detector.

## Signing certificates

The [publisher says](https://mimecastsupport.zendesk.com/hc/en-us/articles/42666077210515-Best-practices-for-using-Incydr-with-EDR-software) Windows insider-risk binaries are Authenticode signed and macOS packages are signed and notarized. It does not publish the current certificate subject, serial, thumbprint, or Apple Team ID in the reviewed page. Those fields must be collected from an installed package before issuing signer-only detections; the certificate array is intentionally empty.

## Company and iconography

[Mimecast's 2024 acquisition announcement](https://www.mimecast.com/newsroom/mimecast-announces-acquisition-of-code42/) dates Code42 to 2001, locates it in Minneapolis, Minnesota, and records Mimecast's acquisition. The `Code42-AAT` service may be hidden from ordinary users, so an absent tray icon is expected; use the [current Incydr product page](https://www.mimecast.com/products/data-protection/) for brand identity and distinguish the separate CrashPlan backup icon.

## Analyst notes

Do not merge `Code42Service.exe`, `/usr/local/crashplan`, or backup-agent TLS ports into this card. Verify package version, process path, signer, deployment region, policy scope, and the registered user on shared devices; the [publisher warns](https://mimecastsupport.zendesk.com/hc/en-us/articles/42666086324115-Install-the-insider-risk-agent) that event user attribution on shared endpoints can differ from the current interactive user.

## TPRM intake considerations

**Potential risk.** The sensor records file activity and may upload exposure-event files or metadata to Incydr, creating employee-monitoring, data residency, and retention obligations. Deployment as System/root gives the agent broad endpoint access.

**Questions and evidence to request.** Identify tenant region, exact monitored channels and file-content capture, shared-device attribution controls, employee notice, policy exemptions, admin roles and MFA, evidence retention, subprocessors, endpoint update/signing controls, breach notification, and deletion on offboarding. Confirm whether any legacy backup agent is separately contracted.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:44:34Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-scoped security or malware research was established in the six-month review window. Check current publisher advisories and independent reporting before relying on this list.
