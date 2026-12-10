---
title: Cybereason Defense Platform
slug: cybereason-defense-platform
category: endpoint-security
summary: Endpoint detection and response platform with Cybereason ActiveProbe sensor and centralized investigation.
vendor: Cybereason / LevelBlue
website: https://www.cybereason.com/platform
updated: '2026-12-10'
updated_utc: '2026-12-10T16:01:32Z'
supported_os:
- name: Windows
  scope: ActiveProbe sensor for Windows endpoints.
  source: https://www.cybereason.com/hubfs/dam/collateral/previews/cr-defense-platform-implementation-preview.pdf#page=1
  source_party: first-party
- name: macOS
  scope: Cybereason sensor for Mac endpoints.
  source: https://www.cybereason.com/hubfs/dam/collateral/previews/cr-defense-platform-implementation-preview.pdf#page=1
  source_party: first-party
- name: Linux
  scope: Cybereason sensor for supported Linux endpoints.
  source: https://www.cybereason.com/hubfs/dam/collateral/previews/cr-defense-platform-implementation-preview.pdf#page=1
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: AmSvc.exe
    role: ActiveProbe Windows main service executable.
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
    detect: true
  - value: minionhost.exe
    role: ActiveProbe Windows child/service component.
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
    detect: true
  - value: ExecutionPreventionSvc.exe
    role: Windows prevention service; feature-dependent.
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Cybereason ActiveProbe\
    role: Windows ActiveProbe installation root.
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: cybereasonsensor
      role: Mac Cybereason sensor executable.
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
      detect: true
    - value: cybereasonav
      role: Mac AV component, feature-dependent.
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
      detect: false
    paths:
    - value: /Library/PreferencePanes/activeprobe.prefPane/Contents/MacOS/
      role: Mac ActiveProbe executable bundle; case may vary by package.
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: cybereason-sensor
      role: Linux Cybereason sensor observed under vendor namespace.
      source: https://stackoverflow.com/questions/75531327/top-command-doesnt-show-me-the-full-path-of-command
      source_party: third-party
      detect: true
    paths:
    - value: /opt/cybereason/sensor/bin/cybereason-sensor
      role: Linux executable observed in product-specific process output.
      source: https://stackoverflow.com/questions/75531327/top-command-doesnt-show-me-the-full-path-of-command
      source_party: third-party
      detect: true
recent_research: []
---

# Cybereason Defense Platform

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cybereason%20Defense%20Platform). No exact current Cybereason Defense Platform sensor CPE was established; do not substitute product-family or older ActiveProbe identifiers.

## Application brief

The Cybereason Defense Platform collects endpoint activity for behavioral detection, investigation, and response. Its ActiveProbe package is distinct from generic Linux EDR agents and from Cybereason management infrastructure. A [first-party implementation preview](https://www.cybereason.com/hubfs/dam/collateral/previews/cr-defense-platform-implementation-preview.pdf#page=1) lists Windows, macOS, and Linux.

## Endpoint footprint

Fortinet’s [security-tool exclusion reference](https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902) identifies Windows `AmSvc.exe`, `minionhost.exe`, and prevention components beneath `C:\Program Files\Cybereason ActiveProbe\`; it also lists Mac sensor executables in the ActiveProbe preference-pane bundle. A [Linux process observation](https://stackoverflow.com/questions/75531327/top-command-doesnt-show-me-the-full-path-of-command) shows `/opt/cybereason/sensor/bin/cybereason-sensor`. These are third-party scoped observations, so verify installed package version and service provenance. Reviewed 2026-12-10T16:01:32Z UTC.

## Network telemetry

The sensor communicates with the configured Cybereason/LevelBlue management environment. No universal tenant FQDN or fixed egress domain was verified. Require process/path plus configured tenant endpoint before asserting network presence.

## Signing certificates

A current publisher-signed sensor certificate and certificate digest were not established. Check the deployed ActiveProbe package and OS code signature; the acquired product may retain Cybereason identity after LevelBlue ownership.

## Company and iconography

Cybereason was founded in 2012; its [company announcement](https://www.cybereason.com/press/-cybereason-welcomes-congressman-joe-kennedy-iii-to-headquarters) locates headquarters in Boston, with Israeli founding roots documented by [CyberIndex](https://cyberindex.com/vendors/cybereason). [LevelBlue acquired the company in 2025](https://www.levelblue.com/blogs/levelblue-blog/levelblues-epic-2025-a-year-of-acquisitions-and-filling-our-trophy-case/). Use the current product branding, and confirm the contracting entity.

## Analyst notes

The platform label is broader than the sensor binary. Require sensor service, path, version, and tenant enrollment; third-party path observations may reflect older packages.

## TPRM intake considerations

**Potential risk.** ActiveProbe has privileged telemetry and response access. Ownership transition can change data processors, support, and subprocessor terms.

**Questions and evidence to request.** Request tenant region, event/file sample retention, response authority, RBAC/MFA/audit, new LevelBlue processor list, supported sensor builds, Mac extension permissions, Linux distributions, update provenance, and offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:01:32Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
