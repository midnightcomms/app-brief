---
title: Zecurit
slug: zecurit
category: rmm
summary: Cloud-managed endpoint inventory, remote access and RMM agent across desktop operating systems.
vendor: Zecurit Technologies Private Limited
website: https://zecurit.com/
supported_os:
- name: Windows
  scope: Vendor documents a Local System agent installed from EXE or MSI.
  source: https://zecurit.com/help/remote-access/device-enrollment/zecurit-agent-overview/
  source_party: first-party
- name: macOS
  scope: Vendor documents a privileged launch daemon installed from PKG.
  source: https://zecurit.com/help/asset-management/device-enrollment/manual-device-enrollment/enrollment-via-manual-download/
  source_party: first-party
- name: Linux
  scope: Vendor documents root/sudo agent installation from shell or packages.
  source: https://zecurit.com/help/asset-management/device-enrollment/manual-device-enrollment/enrollment-via-manual-download/
  source_party: first-party
indicators:
  binaries:
  - value: ZecuritAgentService.exe
    role: Windows management service image observed in static package and independent campaign review.
    source: https://lolrmm.io/tools/zecurit/
    source_party: third-party
  - value: ZecuritRemoteTools.exe
    role: Windows remote-tools component in extracted agent package; context only.
    source: https://lolrmm.io/tools/zecurit/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Zecurit\Agent\ZecuritAgentService.exe
    role: Observed Windows default service path corroborated by independent research.
    source: https://zerobec.com/blog/zecurit-rmm-abuse-docusign-phishing
    source_party: third-party
  - value: C:\Program Files\Zecurit\Agent\Storage\AgentSettings.json
    role: Agent configuration in observed package; context only.
    source: https://lolrmm.io/tools/zecurit/
    source_party: third-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes:
    - value: agentService
      role: Linux agent executable in statically inspected vendor package.
      source: https://lolrmm.io/tools/zecurit/
      source_party: third-party
    paths:
    - value: /usr/local/zecurit_agent/bin/agentService
      role: Observed Linux packaged service image.
      source: https://lolrmm.io/tools/zecurit/
      source_party: third-party
    - value: /etc/systemd/system/zecurit_agent.service
      role: Observed Linux systemd unit; context only.
      source: https://lolrmm.io/tools/zecurit/
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: Service
      role: Generic service executable; use product path.
      source: https://lolrmm.io/tools/zecurit/
      source_party: third-party
      detect: false
    paths:
    - value: /Library/zecurit_agent/bin/Service
      role: Observed macOS package service image.
      source: https://lolrmm.io/tools/zecurit/
      source_party: third-party
    - value: /Library/LaunchDaemons/com.zecurit_agent.service.plist
      role: Observed macOS LaunchDaemon; context only.
      source: https://lolrmm.io/tools/zecurit/
      source_party: third-party
      detect: false
recent_research:
- title: 'Zecurit RMM Abuse Demands Attention: DocuSign Phishing Delivers a Signed Agent'
  url: https://zerobec.com/blog/zecurit-rmm-abuse-docusign-phishing
  published_utc: '2026-09-29'
  scope_note: Signed legitimate agent was delivered by a phishing chain; tenant enrollment and actor
    identity require separate proof.
updated: '2026-12-07'
updated_utc: '2026-12-07T13:05:28Z'
---

# Zecurit

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Zecurit). No exact Zecurit agent CPE was established from the NVD Dictionary keyword review.

## Application brief

[Zecurit](https://zecurit.com/) combines device inventory, remote access, patching and optional remote script or software deployment. The [vendor agent overview](https://zecurit.com/help/remote-access/device-enrollment/zecurit-agent-overview/) says the agent runs with platform privileges and collects only enabled modules. [ZeroBEC](https://zerobec.com/blog/zecurit-rmm-abuse-docusign-phishing) independently investigated a signed installer delivered by a phishing campaign; installation under an attacker-controlled tenant is the threat, not the mere existence of legitimate Zecurit software.

## Endpoint footprint

[Zecurit documentation](https://zecurit.com/help/asset-management/device-enrollment/manual-device-enrollment/enrollment-via-manual-download/) lists Windows EXE/MSI, macOS PKG and Linux shell/DEB/RPM deployment. The [LOLRMM static review](https://lolrmm.io/tools/zecurit/) extracted `ZecuritAgentService.exe`, `ZecuritAgentRegister.exe`, `ZecuritRemoteTools.exe` and `ZecuritScreenReaderService.exe` from a Windows package, plus `/usr/local/zecurit_agent/bin/agentService` for Linux and `/Library/zecurit_agent/bin/Service` for macOS. [ZeroBEC](https://zerobec.com/blog/zecurit-rmm-abuse-docusign-phishing) independently corroborated the Windows `%PROGRAMFILES%\Zecurit\Agent\ZecuritAgentService.exe` service path. Unix paths are package observations and should be verified against installed version before enforcement.

## Operating system support

**Windows**, **macOS**, **Linux**. Deployment type and installer options may change paths.

## Network telemetry

The [vendor overview](https://zecurit.com/help/remote-access/device-enrollment/zecurit-agent-overview/) says the agent communicates with the Zecurit cloud. [LOLRMM](https://lolrmm.io/tools/zecurit/) observes `app.zecurit.com` and `dms.zecurit.com` in agent telemetry; generic CloudFront delivery hosts are not product-specific. Pair egress with the service process and verify the tenant/account identity, especially after email-driven installation.

## Signing certificates

[ZeroBEC](https://zerobec.com/blog/zecurit-rmm-abuse-docusign-phishing) verified a campaign-delivered but legitimate Zecurit installer signed by **ZECURIT TECHNOLOGIES PRIVATE LIMITED**, with a Sept 2026 timestamp. [LOLRMM](https://lolrmm.io/tools/zecurit/) reports the same signer for extracted Windows agent components. The public data reviewed does not supply the full leaf certificate SHA-256 for catalog certificate detection; use the signer as review context, not an authorization allowlist.

## Company and iconography

The [Zecurit site](https://zecurit.com/) supplies product branding and iconography. The inspected Windows installer signer is **ZECURIT TECHNOLOGIES PRIVATE LIMITED**. [ZaubaCorp’s company record](https://www.zaubacorp.com/ZECURIT-TECHNOLOGIES-PRIVATE-LIMITED-U58200TN2025PTC176414) reports that the Indian legal entity was incorporated on **24 January 2025** in Tamil Nadu, **India**; that record is third-party business evidence, not a software-signature validation.

## Analyst notes

[ZeroBEC](https://zerobec.com/blog/zecurit-rmm-abuse-docusign-phishing) describes a 2026 DocuSign-themed lure delivering a signed installer, and distinguishes a separate Zoom-themed delivery. The shared signer/product does not prove shared actor infrastructure. Review email provenance, installer parent, tenant enrollment, remote actions and unexpected script execution. Never classify every signed Zecurit installation as malicious.

## TPRM intake considerations

Ask for contracting entity, cloud hosting and residency, device inventory categories and geolocation controls, administrator MFA and role separation, remote-session consent, script/patch deployment approvals, agent anti-tamper settings, audit retention, incident notice and device offboarding. Require a verified tenant identifier in the approved software inventory.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:03:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Zecurit RMM Abuse Demands Attention: DocuSign Phishing Delivers a Signed Agent](https://zerobec.com/blog/zecurit-rmm-abuse-docusign-phishing) — Signed legitimate agent was delivered by a phishing chain; tenant enrollment and actor identity require separate proof.

## Credits and sources

- [ZaubaCorp Zecurit company record](https://www.zaubacorp.com/ZECURIT-TECHNOLOGIES-PRIVATE-LIMITED-U58200TN2025PTC176414) (Third party; legal incorporation)
- [https://zecurit.com/help/remote-access/device-enrollment/zecurit-agent-overview/](https://zecurit.com/help/remote-access/device-enrollment/zecurit-agent-overview/) (First party; agent scope and privileges)
- [https://zecurit.com/help/asset-management/device-enrollment/manual-device-enrollment/enrollment-via-manual-download/](https://zecurit.com/help/asset-management/device-enrollment/manual-device-enrollment/enrollment-via-manual-download/) (First party; OS packages)
- [https://zerobec.com/blog/zecurit-rmm-abuse-docusign-phishing](https://zerobec.com/blog/zecurit-rmm-abuse-docusign-phishing) (Third party; independent path, signer and abuse case)
- [https://lolrmm.io/tools/zecurit/](https://lolrmm.io/tools/zecurit/) (Third party; extracted endpoint artifacts)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM credit)
