---
title: Faronics Deep Freeze
slug: faronics-deep-freeze
category: rmm
summary: Endpoint reboot-to-restore software with remote configuration and management options.
vendor: Faronics Corporation
website: https://www.faronics.com/products/deep-freeze
supported_os:
- name: Windows
  scope: Deep Freeze Windows service for frozen/thawed volume state.
  source: https://www.faronics.com/products/deep-freeze
  source_party: first-party
- name: macOS
  scope: Separate Deep Freeze Mac service available through Deep Freeze Cloud policy.
  source: https://docs.faronics.com/deep-freeze-cloud/using-deep-freeze-cloud-console/deep-freeze-mac-service
  source_party: first-party
indicators:
  binaries:
  - value: DFServ.exe
    role: Deep Freeze Windows service component.
    source: https://www.processchecker.com/file/DFServ.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\Faronics\Deep Freeze\Install C-0\DFServ.exe
    role: Service image in reviewed Faronics/third-party install inventory.
    source: https://www.faronics.com/anti-executable-additions-to-local-control-list-report
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
---

# Faronics Deep Freeze

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Faronics%20Deep%20Freeze). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

Deep Freeze protects a workstation baseline by discarding changes to frozen volumes after reboot. Administrators can centrally manage protection state, deployment and updates through Faronics management products. This is not a remote desktop product; the management and privileged state-change capability is why it is tracked within the RMM priority set. [Faronics Corporation](https://www.faronics.com/products/deep-freeze) publishes the product; [LOLRMM](https://lolrmm.io/tools/faronics-deep-freeze/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `DFServ.exe` — Deep Freeze Windows service component. ([third party](https://www.processchecker.com/file/DFServ.exe.html))

**Windows folders and paths**

- `C:\Program Files\Faronics\Deep Freeze\Install C-0\DFServ.exe` — Service image in reviewed Faronics/third-party install inventory. ([first party](https://www.faronics.com/anti-executable-additions-to-local-control-list-report))

**macOS evidence gap.** Faronics documents a separate Deep Freeze Mac service and Cloud policies, but this review did not verify its resident executable or install path. No Mac process/path detection is generated. ([first party](https://docs.faronics.com/deep-freeze-cloud/using-deep-freeze-cloud-console/deep-freeze-mac-service))

## Operating system support

**Windows**, **macOS** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

Deep Freeze management may use Faronics Cloud or a customer-hosted console. A standalone endpoint may have no persistent connection to a public Faronics domain. Use the DFServ.exe service and its management-server configuration before treating cloud.faronics.com or update hosts as attributable agent destinations.

## Signing certificates

A reviewed source reports the signer name **Faronics Corporation** for a product sample ([source](https://lolrmm.io/tools/faronics-deep-freeze/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

Faronics Corporation says it was founded in 1996 and is based in Vancouver, Canada. Deep Freeze is a separate Faronics product with its own snowflake/ice themed iconography; it should not be merged with Faronics Core or Insight.

## Analyst notes

The reviewed DFServ.exe path is from a historical Windows build; it does not describe the separate macOS service. Confirm the edition, currently installed version, freeze/thaw state and whether the device is centrally managed. A maintenance window may intentionally change protection state; unauthorized thawing can persist changes across reboot.

## TPRM intake considerations

Request management-plane ownership, administrator MFA, authorization for thaw and policy changes, logging of reboot and protection state, software-update coordination, recovery keys, backup exclusions, incident response and offboarding procedures. Determine whether cloud or on-prem management has external access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [Deep Freeze Mac service](https://docs.faronics.com/deep-freeze-cloud/using-deep-freeze-cloud-console/deep-freeze-mac-service) (first party)
- [LOLRMM Faronics Deep Freeze record](https://lolrmm.io/tools/faronics-deep-freeze/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Deep Freeze product](https://www.faronics.com/products/deep-freeze) (first party)
- [Faronics file exclusion report](https://www.faronics.com/anti-executable-additions-to-local-control-list-report) (first party)
- [DFServ process record](https://www.processchecker.com/file/DFServ.exe.html) (third party)
