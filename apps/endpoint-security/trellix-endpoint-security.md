---
title: Trellix Endpoint Security (ENS)
slug: trellix-endpoint-security
category: endpoint-security
summary: ENS client suite for policy-managed malware prevention, firewall, web control, and adaptive threat protection.
vendor: Trellix
website: https://www.trellix.com/products/endpoint-security/
updated: '2026-12-10'
updated_utc: '2026-12-10T15:50:53Z'
supported_os:
- name: Windows
  scope: ENS 10.7/26.x client; modules depend on installed bundle and policy.
  source: https://docs.trellix.com/docs/endpoint-security-ens
  source_party: first-party
- name: macOS
  scope: ENS for Mac Threat Prevention; separate Mac packaging and permissions.
  source: https://docs.trellix.com/v1/docs/enable-self-protection-on-a-standalone-mac
  source_party: first-party
- name: Linux
  scope: ENS for Linux Threat Prevention/Firewall; supported distributions and modules vary.
  source: https://docs.trellix.com/docs/key-features-43
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: mfetp.exe
    role: Windows ENS Threat Prevention service; McAfee legacy name is retained in the Trellix build.
    source: https://docs.trellix.com/docs/update-command-line-interface
    source_party: first-party
    detect: true
  - value: mfeesp.exe
    role: Windows ENS Platform service; vendor release notes confirm this executable.
    source: https://docs.trellix.com/docs/trellix-endpoint-security-ens-10-7-18
    source_party: first-party
    detect: true
  - value: mfevtps.exe
    role: Windows ENS platform component, documented in 10.7.18 release notes; corroborate installed module.
    source: https://docs.trellix.com/docs/trellix-endpoint-security-ens-10-7-18
    source_party: first-party
    detect: false
  - value: amcfg.exe
    role: Windows ENS Threat Prevention CLI; on-demand utility, not resident presence.
    source: https://docs.trellix.com/docs/update-command-line-interface
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\McAfee\Endpoint Security\
    role: ENS Windows install root inferred from vendor-documented default Threat Prevention child folder; confirm
      actual package path.
    source: https://docs.trellix.com/docs/update-command-line-interface
    source_party: first-party
    detect: true
  - value: C:\Program Files\McAfee\Endpoint Security\Threat Prevention\
    role: Vendor default Windows Threat Prevention directory, containing amcfg.exe.
    source: https://docs.trellix.com/docs/update-command-line-interface
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: fmpd
      role: ENS for Mac FMPD service, product-scoped in Trellix's 2026 guidance.
      source: https://docs.trellix.com/v1/docs/enable-self-protection-on-a-standalone-mac
      source_party: first-party
      detect: true
    - value: VShieldScanner
      role: ENS for Mac scanner binary in a current university deployment guide; confirm package revision.
      source: https://www.it.cam.ac.uk/security/antivirus/install-antivirus-software-macos-devices
      source_party: third-party
      detect: false
    paths:
    - value: /usr/local/McAfee/fmp/bin64/fmpd
      role: Mac ENS executable path in the University of Cambridge 26.11 deployment guide.
      source: https://www.it.cam.ac.uk/security/antivirus/install-antivirus-software-macos-devices
      source_party: third-party
      detect: true
    - value: /usr/local/McAfee/AntiMalware/VShieldScanner
      role: Mac scanner executable in the 26.11 deployment guide; component context.
      source: https://www.it.cam.ac.uk/security/antivirus/install-antivirus-software-macos-devices
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: mfetpd
      role: ENS Linux Threat Prevention daemon; vendor lists its daemon log/component name.
      source: https://docs.trellix.com/docs/key-features-43
      source_party: first-party
      detect: true
    - value: mfeespd
      role: ENS Linux Platform daemon; vendor lists its daemon log/component name.
      source: https://docs.trellix.com/docs/key-features-43
      source_party: first-party
      detect: true
    - value: mfefwd
      role: ENS Linux Firewall daemon; only if Firewall module is installed.
      source: https://docs.trellix.com/docs/key-features-43
      source_party: first-party
      detect: false
    paths: []
recent_research: []
---

# Trellix Endpoint Security (ENS)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trellix%20Endpoint%20Security). The exact current ENS 10.7/26.x suite CPE was not established. NVD's Trellix endpoint_security 35.x/endpoint_security_agent 36.x records describe a separate HX-line agent, while endpoint_security_web_control is only an ENS module. Legacy McAfee ENS CPEs require OS and version review.

## Application brief

[Trellix Endpoint Security](https://www.trellix.com/products/endpoint-security/) is the ENS prevention client, separate from Trellix Endpoint Security HX. The [current ENS overview](https://docs.trellix.com/docs/overview-of-trellix-endpoint-security-ens-1) describes Threat Prevention, Firewall, Web Control, and Adaptive Threat Protection modules that can be installed and managed independently. Trellix ePO policy and agent communication are additional components; an ePO/Trellix Agent process alone does not prove ENS. [AV-Comparatives](https://av-comparatives.org/tests/business-security-test-august-september-2026-factsheet/) included Trellix endpoint protection in its 2026 business testing.

## Endpoint footprint

On Windows, Trellix's [ENS CLI guide](https://docs.trellix.com/docs/update-command-line-interface) requires the running Threat Prevention service `mfetp.exe` and gives `C:\Program Files\McAfee\Endpoint Security\Threat Prevention\` as the default CLI directory. The [10.7.18 release notes](https://docs.trellix.com/docs/trellix-endpoint-security-ens-10-7-18) mention `mfeesp.exe` and `mfevtps.exe`; the latter is component context, not a required service. McAfee directory names remain in this Trellix product.

For macOS, [Trellix guidance](https://docs.trellix.com/v1/docs/enable-self-protection-on-a-standalone-mac) names the FMPD service. A [University of Cambridge 26.11 installation guide](https://www.it.cam.ac.uk/security/antivirus/install-antivirus-software-macos-devices) provides the exact `/usr/local/McAfee/fmp/bin64/fmpd` and scanner paths. For Linux, Trellix's [ENS Linux component guide](https://docs.trellix.com/docs/key-features-43) names `mfetpd`, `mfeespd`, and optional Firewall `mfefwd`. Confirm daemon package ownership and exact paths on the installed release.

Reviewed 2026-12-10T15:50:53Z UTC. Module choices and ePO-managed versus standalone installation change the footprint.

## Network telemetry

The [ENS management description](https://docs.trellix.com/docs/how-endpoint-security-works) ties policy, update, and reporting traffic to Trellix Agent/ePO. No fixed agent destination applies to all on-premises and SaaS tenants. Review the local ePO/relay configuration and correlate network events with ENS component paths and the Trellix Agent identity. Generic `trellix.com` DNS is insufficient.

## Signing certificates

A [historical third-party `mfetp.exe` sample](https://www.freefixer.com/library/file/mfetp.exe-287626/) reports the signer **McAfee, Inc.** This name reflects legacy ENS code signing; it does not establish the current Trellix leaf certificate. No current serial or SHA-256 certificate fingerprint was verified. Inspect the installed signed binary before allowlisting.

## Company and iconography

[Trellix's company timeline](https://careers.trellix.com/about-us/) records its creation in **2022** in the **United States** from the McAfee Enterprise and FireEye businesses. Its current [product site](https://www.trellix.com/products/endpoint-security/) provides the Trellix ENS wordmark and iconography; McAfee path names are product lineage, not a separate current publisher. Confirm the contracting entity and ePO deployment model.

## Analyst notes

Require the ENS package/version and at least one ENS component process under the expected path. Distinguish ENS 10.7/26.x from HX agents, Trellix DLP, and generic Trellix Agent. Firewall and Web Control may be absent. Treat the listed signer as historical only.

## TPRM intake considerations

**Potential risk.** ENS inspects files, process behavior, and potentially network/web activity at privileged level. ePO operators can change policy and exclusions. Evaluate SaaS versus on-prem management, telemetry transfer, sample submission, and update trust.

**Questions and evidence to request.** Confirm licensed modules by OS, ePO hosting and region, administrator/MSSP access, SSO/MFA and audit logs, exclusion and response approval, sample and reputation sharing, retention, tamper protection, patch cadence, Mac permissions, Linux distribution support, and removal/recovery procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:50:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No ENS-specific vulnerability or malware research story within the six-month window passed the product-identity review. Trellix HX and general Trellix research are separate.
