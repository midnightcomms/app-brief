---
title: Morphisec Protector
slug: morphisec-protector
category: endpoint-security
summary: Morphisec endpoint prevention agent with Windows, macOS, and Linux coverage; Windows package indicators are version scoped.
vendor: Morphisec
website: https://www.morphisec.com/platform/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:26:42Z'
supported_os:
- name: Windows
  scope: Morphisec Protector 8.8.0 Windows endpoint package; product modules and deployment options vary.
  source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
  source_party: third-party
- name: macOS
  scope: Current Morphisec Protector platform coverage, with a different prevention feature set from Windows.
  source: https://www.morphisec.com/platform/
  source_party: first-party
- name: Linux
  scope: Current Morphisec Protector platform coverage, with a different prevention feature set from Windows.
  source: https://www.morphisec.com/platform/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: ProtectorAgent.exe
    role: Primary agent executable in the observed Morphisec Protector 8.8.0 Windows package.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: true
  - value: ProtectorService64.exe
    role: Protection service executable in the observed Morphisec Protector 8.8.0 Windows package.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: true
  - value: ApplicationInventory64.exe
    role: Application inventory module; may depend on enabled platform capabilities.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: false
  - value: ProtectorTrayIcon.exe
    role: User interface tray process; may be absent from headless systems.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: false
  - value: RansomwareService64.exe
    role: Ransomware prevention module executable.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: false
  - value: Updater.exe
    role: Package updater; generic name requires product path and package corroboration.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: false
  - value: WDService.exe
    role: Windows Defender integration module; generic name requires product path corroboration.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Morphisec\bin\
    role: Executable directory for Morphisec Protector 8.8.0 Windows package; paired with active process names.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: true
  - value: C:\Program Files\Morphisec\logs\
    role: Observed Windows package logs directory, not proof of a live agent.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: false
  - value: C:\Program Files\Morphisec\Ransom\
    role: Observed ransomware protection data directory, not an executable identity.
    source: https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm
    source_party: third-party
    detect: false
  domains: []
  certificates: []
platform_indicators: {}
recent_research:
- title: Morphisec Launches AI Usage Control to Govern Enterprise AI Agents and Identities
  url: https://www.securityinfowatch.com/cybersecurity/news/55394876/morphisec-launches-ai-usage-control-to-govern-enterprise-ai-agents-and-identities
  published_utc: '2026-07-31'
  scope_note: Third-party security product coverage says the AI governance module runs through the existing Protector agent on Windows, macOS, and Linux; it is not a vulnerability finding.
  source_party: third-party
---

# Morphisec Protector

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Morphisec%20Protector). No exact current Morphisec Protector 8.x CPE established; the historical unified_threat_prevention_platform CPE covers older release lines only.

## Application brief

[Morphisec Protector](https://www.morphisec.com/platform/) is the endpoint agent for Morphisec's prevention platform. The publisher describes memory-level Automated Moving Target Defense, ransomware impact protection, data exfiltration controls, and optional exposure and AI governance modules. Windows has the fuller runtime protection stack; the publisher describes macOS and Linux as having anti-ransomware and exfiltration protection with different capability coverage. [OPSWAT's partner listing](https://www.opswat.com/partners/morphisec) independently identifies Morphisec Protector 8.x as a Windows anti-malware product. These sources establish product identity and availability, not a claim about exact installed-base rank. NVD's historical `cpe:2.3:a:morphisec:unified_threat_prevention_platform:*:*:*:*:*:*:*:*` covers older release lines associated with [CVE-2020-14418](https://nvd.nist.gov/vuln/detail/CVE-2020-14418); it is not applied to the current 8.x package.

## Endpoint footprint

A [third-party inventory of Morphisec Protector 8.8.0](https://www.advanceduninstaller.com/Morphisec-Protector-e13198d0f09ec634f8fe3b6a42be8e3e-application.htm) records `ProtectorAgent.exe` and `ProtectorService64.exe` under `C:\Program Files\Morphisec\bin\`; the generated presence hunts pair these names with that directory. It also lists `ApplicationInventory64.exe`, `ProtectorTrayIcon.exe`, `RansomwareService64.exe`, `Updater.exe`, and `WDService.exe` as contextual package files, plus `C:\Program Files\Morphisec\logs\` and `C:\Program Files\Morphisec\Ransom\`. The inventory is version-specific and identifies files left on inspected systems; verify the current package, running services, signer, and management enrollment before treating it as active protection. Mac and Linux process and installation paths have not been independently verified, so no native executable detector is published for those systems. Reviewed 2026-12-10T16:26:42Z UTC.

## Operating system support

Windows, macOS, and Linux are supported by the [current Morphisec platform](https://www.morphisec.com/platform/). Windows 8.8.0 has the specific package inventory above; macOS and Linux require further process/path research before endpoint presence can be inferred from this brief's detections.

## Network telemetry

Morphisec says endpoints are managed from a central Security Center. No verified tenant-independent hostname was established as an exclusive Protector agent destination. Correlate actual connections with the enterprise tenant and deployment policy rather than treating visits to `morphisec.com` as installation evidence.

## Signing certificates

The current 8.8.0 package inventory names Morphisec as the software publisher but does not expose a verified Authenticode signer subject, certificate fingerprint, or expiry for the endpoint files. The [company's legal page](https://www.morphisec.com/terms-of-use/) identifies Morphisec Information Security 2014 Ltd.; that legal name is **not** a verified code-signing subject. Inspect the exact deployed executables and macOS/Linux packages for signing evidence before creating signer detections.

## Company and iconography

A [Morphisec company announcement](https://www.morphisec.com/blog/newsroom-cyber-security-innovator-morphisec-raises-7m-series-a-funding-round/) says the company launched in **2014** in **Be'er Sheva, Israel**. [Israeli corporate records](https://en.checkid.co.il/company/MORPHISEC%2BINFORMATION%2BSECURITY%2B2014%2BLTD-0O35lJb-515095651) identify Morphisec Information Security 2014 Ltd. as an Israeli company incorporated in 2014; the [current company page](https://www.morphisec.com/about-us/) lists a New York global headquarters and a Be'er Sheva R&D center. The current platform page carries the Morphisec wordmark and Protector identity. Confirm the contracting entity, regional hosting, and licensed modules during intake.

## Analyst notes

`ProtectorAgent.exe` and `ProtectorService64.exe` are more specific than generic `Updater.exe` or `WDService.exe`, but path pairing still shows only observed software presence. It does not prove the agent is healthy or that every prevention module is enabled. A second product or older package may use a different agent layout; preserve the 8.8.0 version scope.

## TPRM intake considerations

**Potential risk.** The platform can inspect and intervene in endpoint process activity, govern data movement, and collect incident telemetry. Central policy or update errors can affect a large estate. Capability and data collection vary by OS and licensed modules.

**Questions and evidence to request.** Ask for current installer manifests and signing per OS, minimum OS versions, anti-tamper and update controls, exact outbound endpoints and hosting regions, telemetry and sample collection fields and retention, encryption, administrative roles and MFA, audit export, incident response authority, exclusion approval, and evidence that the promised modules are enabled on each endpoint class.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:26:42Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [Morphisec Launches AI Usage Control to Govern Enterprise AI Agents and Identities](https://www.securityinfowatch.com/cybersecurity/news/55394876/morphisec-launches-ai-usage-control-to-govern-enterprise-ai-agents-and-identities) (2026-07-31, third-party). Product coverage states the new module uses the existing Protector agent across Windows, macOS, and Linux. This is a feature and security control story, not a vulnerability report.
