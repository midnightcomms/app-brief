---
title: FleetDeck
slug: fleetdeck
category: rmm
summary: Windows remote-access agent for device control, terminal access, monitoring, and fleet administration.
vendor: FleetDeck Inc.
website: https://fleetdeck.io/
supported_os:
- name: Windows
  scope: FleetDeck Agent service on enrolled endpoints; Commander is a separate operator role.
  source: https://fleetdeck.io/faq/
  source_party: first-party
indicators:
  binaries:
  - value: fleetdeck_agent_svc.exe
    role: FleetDeck Agent Windows service.
    source: https://github.com/magicsword-io/LOLRMM/issues/112
    source_party: third-party
  - value: fleetdeck_agent.exe
    role: Versioned agent companion; observed under the Agent root.
    source: https://github.com/magicsword-io/LOLRMM/issues/112
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\FleetDeck Agent\fleetdeck_agent_svc.exe
    role: Windows Agent service image from contributor installation evidence.
    source: https://github.com/magicsword-io/LOLRMM/issues/112
    source_party: third-party
  - value: C:\Program Files (x86)\FleetDeck Agent
    role: Versioned companion binaries can reside below this root; context only.
    source: https://github.com/magicsword-io/LOLRMM/issues/112
    source_party: third-party
    detect: false
  domains:
  - value: agentmqtt.fleetdeck.io
    role: Product service, relay, or distribution host; pair with endpoint process and approved tenant.
    source: https://lolrmm.io/tools/fleetdeckio/
    source_party: third-party
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
---

# FleetDeck

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FleetDeck). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

FleetDeck combines a technician console with an installed Windows Agent. The agent enables remote desktop, virtual terminal, reboot and remote management of enrolled devices. A separate commander role may be installed on operator machines; this card targets the endpoint Agent service. [FleetDeck Inc.](https://fleetdeck.io/) publishes the product; [LOLRMM](https://lolrmm.io/tools/fleetdeckio/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `fleetdeck_agent_svc.exe` — FleetDeck Agent Windows service. ([third party](https://github.com/magicsword-io/LOLRMM/issues/112))
- `fleetdeck_agent.exe` — Versioned agent companion; observed under the Agent root. ([third party](https://github.com/magicsword-io/LOLRMM/issues/112))

**Windows folders and paths**

- `C:\Program Files (x86)\FleetDeck Agent\fleetdeck_agent_svc.exe` — Windows Agent service image from contributor installation evidence. ([third party](https://github.com/magicsword-io/LOLRMM/issues/112))
- `C:\Program Files (x86)\FleetDeck Agent` — Versioned companion binaries can reside below this root; context only. ([third party](https://github.com/magicsword-io/LOLRMM/issues/112))

## Operating system support

**Windows** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

LOLRMM lists agentmqtt.fleetdeck.io as an agent message endpoint and HTTPS to fleetdeck.io services. Check the enrolled account and service process when attributing network flows. Do not confuse FleetDeck.io with similarly named FleetDeck.co products.

**Reviewed hostname leads**

- `agentmqtt.fleetdeck.io` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/fleetdeckio/))

## Signing certificates

A reviewed source reports the signer name **FLEETDECK INC.** for a product sample ([source](https://lolrmm.io/tools/fleetdeckio/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

FleetDeck Inc. is reported as a US company operating from California; third-party startup directories date the product around 2019. The official FleetDeck site provides its device-fleet branding and icon. The signer name FleetDeck Inc. appears in reviewed LOLRMM certificate samples.

## Analyst notes

A workstation can run the Agent service without a visible technician UI. Investigate service creation, MSI origin, tenant enrollment, outbound agent MQTT connection, recent remote sessions and commander accounts. The versioned companion path is not suitable as one fixed detection string.

## TPRM intake considerations

Request console MFA/SSO, tenant segregation, access approval, remote terminal and file controls, session auditability, message/relay architecture, data and log retention, update signing, subcontractors, incident notice and offboarding that revokes agent enrollment.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [LOLRMM FleetDeck record](https://lolrmm.io/tools/fleetdeckio/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [FleetDeck FAQ](https://fleetdeck.io/faq/) (first party)
- [Agent evidence issue](https://github.com/magicsword-io/LOLRMM/issues/112) (third party)
