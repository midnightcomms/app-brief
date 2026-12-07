---
title: IT Agent
slug: it-agent
vendor: IT Agent, Inc.
website: https://www.itagent.com/
summary: Cross-platform RMM combining Duet-powered remote access with monitoring, patching and automation.
category: rmm
supported_os:
- name: Windows
  scope: Windows IT Agent RMM Sender components in reviewed signed package.
  source: https://www.itagent.com/it-agent-remote-access
  source_party: first-party
- name: macOS
  scope: Vendor supports Intel and Apple Silicon macOS deployments.
  source: https://www.itagent.com/it-agent-remote-access
  source_party: first-party
- name: Linux
  scope: Vendor supports Linux remote-access deployments.
  source: https://www.itagent.com/it-agent-remote-access
  source_party: first-party
indicators:
  binaries:
  - value: ITAgentRMMSender.exe
    role: Windows RMM Sender component, separate from Duet Display.
    source: https://lolrmm.io/tools/it-agent/
    source_party: third-party
  - value: ITAgentRMMSenderSL.exe
    role: Windows RMM Sender service launcher.
    source: https://lolrmm.io/tools/it-agent/
    source_party: third-party
  - value: ITAgentRMMSenderUpdater.exe
    role: Windows RMM Sender updater.
    source: https://lolrmm.io/tools/it-agent/
    source_party: third-party
  paths: []
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# IT Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=it%20agent). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

IT Agent is a remote monitoring and management product that combines Duet-powered remote access with endpoint status, operating-system and app patching, policy automation and scripts. It is distinct from a standalone Duet Display install. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

LOLRMM inspected three signed Windows components: `ITAgentRMMSender.exe`, `ITAgentRMMSenderSL.exe` and `ITAgentRMMSenderUpdater.exe`. Its evidence gives filenames but no reliable fixed installation directory, so this card publishes process-name hunts only. The vendor supports macOS and Linux, yet the inspected package did not reveal resident Unix paths or processes; these remain explicit research gaps.

## Operating system support

Windows: Windows IT Agent RMM Sender components in reviewed signed package.; macOS: Vendor supports Intel and Apple Silicon macOS deployments.; Linux: Vendor supports Linux remote-access deployments.

## Network telemetry

The product connects managed devices to an IT Agent cloud tenant; no exact stable agent hostname was verified from vendor documentation. Avoid using the public marketing domain as an agent indicator. Resolve the tenant endpoint from an approved install.

## Signing certificates

LOLRMM verified `IT Agent, Inc.` Authenticode signatures on the three reviewed Windows RMM Sender binaries. The sample record lists a DigiCert chain, but no validated leaf SHA-256 fingerprint suitable for a certificate rule.

## Company and iconography

IT Agent, Inc. operates the IT Agent product and uses Duet technology for remote access. A Florida registration record confirms a Miami address for a US foreign corporation, but its original incorporation year remains unverified. The official site supplies the green/black IT Agent logo and product dashboard imagery.

## Analyst notes

The RMM Sender names should not be conflated with Duet Display binaries. Validate cloud tenant, package source, deployment approval, patch jobs and remote sessions; filenames can be copied by an unrelated executable.

## TPRM intake considerations

Request exact contracting entity, subprocessor and data-region details, MFA/RBAC, remote-session consent, patch approval, script controls, tenant isolation, audit export, signing/update lifecycle, incident notice and agent offboarding.

**Intake evidence requests**

- Which IT Agent tenant and Duet remote-access identity owns the sender?
- Show technician MFA, patch/script permissions and remote-session consent controls.
- Provide cloud data region, audit export and retention for device inventory.
- How are RMM Sender components and Duet access independently revoked?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [IT Agent remote access](https://www.itagent.com/it-agent-remote-access) (First Party)
- [IT Agent RMM overview](https://www.itagent.com/remote-monitoring-management) (First Party)
- [Florida registration record](https://www.flcompany.info/companies/F25000000596/) (Third Party)
- [LOLRMM IT Agent package analysis](https://lolrmm.io/tools/it-agent/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
