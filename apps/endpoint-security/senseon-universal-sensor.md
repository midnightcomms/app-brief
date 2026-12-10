---
title: SenseOn Universal Sensor
slug: senseon-universal-sensor
category: endpoint-security
summary: SenseOn endpoint sensor for EDR telemetry and, where licensed and supported, prevention from one managed
  client.
vendor: SenseOn
website: https://www.senseon.io/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:14:14Z'
supported_os:
- name: Windows
  scope: Universal Sensor v7+ EDR and optional EPP.
  source: https://docs.senseon.io/en/latest/endpoint_requirements/
  source_party: first-party
- name: macOS
  scope: Universal Sensor v7+ EDR and optional EPP with Full Disk Access.
  source: https://docs.senseon.io/en/latest/endpoint_requirements/
  source_party: first-party
- name: Linux
  scope: Universal Sensor EDR; vendor says Linux EPP is unavailable.
  source: https://docs.senseon.io/en/latest/endpoint_requirements/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: senseon-seed.exe
    role: Sensor lifecycle service.
    source: https://docs.senseon.io/en/latest/endpoint_requirements/
    source_party: first-party
    detect: true
  - value: senseon-broker.exe
    role: Sensor telemetry broker.
    source: https://docs.senseon.io/en/latest/endpoint_requirements/
    source_party: first-party
    detect: true
  - value: senseon-bootstrapper.exe
    role: Installer and update broker; intermittent.
    source: https://docs.senseon.io/en/latest/endpoint_requirements/
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\senseon-see\
    role: Windows Universal Sensor installation root.
    source: https://docs.senseon.io/en/latest/endpoint_requirements/
    source_party: first-party
    detect: true
  - value: C:\Program Files\senseon-bootstrapper\
    role: Windows updater root; not protection proof alone.
    source: https://docs.senseon.io/en/latest/endpoint_requirements/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: senseon-see
      role: macOS telemetry collection process.
      source: https://docs.senseon.io/en/latest/how_universal_sensor_works/
      source_party: first-party
      detect: true
    paths:
    - value: /opt/senseon-see/
      role: macOS sensor installation root.
      source: https://docs.senseon.io/en/latest/endpoint_requirements/
      source_party: first-party
      detect: true
  Linux:
    processes:
    - value: senseon-seed
      role: Linux main Seed Service executable.
      source: https://docs.senseon.io/en/latest/endpoint_requirements/
      source_party: first-party
      detect: true
    - value: senseon-seei
      role: Linux sensor event component.
      source: https://docs.senseon.io/en/latest/endpoint_requirements/
      source_party: first-party
      detect: true
    paths:
    - value: /usr/bin/senseon-seed
      role: Linux Seed Service binary.
      source: https://docs.senseon.io/en/latest/endpoint_requirements/
      source_party: first-party
      detect: true
    - value: /usr/bin/senseon-seei
      role: Linux sensor event binary.
      source: https://docs.senseon.io/en/latest/endpoint_requirements/
      source_party: first-party
      detect: true
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SenseOn%20Universal%20Sensor
  scope_note: No exact current SenseOn Universal Sensor CPE was established.
cve_snapshot:
  checked_utc: '2026-12-10T16:11:23Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# SenseOn Universal Sensor

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SenseOn%20Universal%20Sensor). No exact current SenseOn Universal Sensor CPE was established.


## Application brief

SenseOn Universal Sensor v7+ collects process, network, file, and authentication events and brokers them to an analysis platform. The [architecture](https://docs.senseon.io/en/latest/how_universal_sensor_works/) names seed, collector, broker, logger, and bootstrapper roles. The vendor [platform matrix](https://docs.senseon.io/en/latest/endpoint_requirements/) says Linux gets EDR but not EPP; a Windows or Mac EPP claim still requires license and policy review.

## Endpoint footprint

The [first-party exclusions table](https://docs.senseon.io/en/latest/endpoint_requirements/) gives exact Windows `senseon-seed.exe` and `senseon-broker.exe`, Mac `senseon-see`, and Linux `/usr/bin/senseon-seed` and `/usr/bin/senseon-seei`. Bootstrapper and broker have different roles. Verify service state and tenant enrollment because a leftover updater directory alone is insufficient. Reviewed 2026-12-10T16:11:23Z UTC.

## Operating system support

Windows: Universal Sensor v7+ EDR and optional EPP.; macOS: Universal Sensor v7+ EDR and optional EPP with Full Disk Access.; Linux: Universal Sensor EDR; vendor says Linux EPP is unavailable.

## Network telemetry

[Vendor architecture](https://docs.senseon.io/en/latest/how_universal_sensor_works/) specifies mutual TLS to `*.snson.net` plus selected AWS S3 buckets. Match TLS peer to approved tenant/region and sensor image; the wildcard is shared infrastructure, not a standalone detector.

## Signing certificates

No current Windows code-signing leaf, Apple Team ID, or Linux package signing fingerprint was established. Inspect a deployed sensor package.

## Company and iconography

[SenseOn’s company page](https://www.senseon.io/about-us) dates its founding to 2017 and distinguishes UK SenseOn Tech Ltd from related U.S. SenseOn Inc. Its [UK agreement](https://www.senseon.io/online-customer-license-agreement-uk) identifies the London contracting entity. The platform uses a dark blue/purple SenseOn wordmark.

## Analyst notes

Vendor installation pages contain shell commands; this brief extracts package facts only. Linux prevention is unsupported in the reviewed matrix; do not label Linux hosts EPP protected from sensor presence.

## TPRM intake considerations

**Potential risk.** The sensor collects privileged endpoint telemetry and can enforce response or prevention when licensed. Cloud storage and incident access are material.

**Questions and evidence to request.** Request modules by OS, tenant region, mTLS trust and buckets, telemetry/sample fields, retention, response roles/MFA/audit, Mac Full Disk Access profile, Linux distro support, signing chain, and removal controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:11:23Z. This is not a claim of zero vulnerabilities.


## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
