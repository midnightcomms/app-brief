---
title: Kabuto
slug: kabuto
summary: Windows repair-shop RMM client for monitoring and remote service actions.
vendor: RepairTech Solutions
website: https://www.repairtechsolutions.com/kabuto/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:49Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kabuto
  scope_note: An NVD keyword search returned no exact product CPE during this review. This does not establish that
    the product has no CVEs; review vendor advisories and later NVD enrichment.
cve_snapshot:
  checked_utc: '2026-12-07T13:38:49Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: Kabuto client installed on a customer PC and associated with a repair-shop account.
  source: https://www.repairtechsolutions.com/documentation/kabuto/
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: Kabuto.App.Runner.exe
    role: Kabuto client runner documented for alert simulation.
    source: https://www.repairtechsolutions.com/documentation/kabuto/
    source_party: first-party
  - value: KabutoSetup.exe
    role: Customer-specific deployment installer; not a resident agent.
    source: https://www.repairtechsolutions.com/documentation/kabuto/
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\RepairTech\Kabuto\Kabuto.App.Runner.exe
    role: Vendor-documented default runner path.
    source: https://www.repairtechsolutions.com/documentation/kabuto/
    source_party: first-party
  - value: C:\Program Files (x86)\Kabuto
    role: Alternate installer-supplied root, depending on OS and parameters.
    source: https://www.repairtechsolutions.com/documentation/kabuto/
    source_party: first-party
    detect: false
  domains:
  - value: kabuto.io
    role: Publisher product domain in LOLRMM; not verified as a fixed client check-in endpoint.
    source: https://lolrmm.io/tools/kabuto/
    source_party: third-party
    detect: false
  certificates: []
windows_process_path_guard: true
---

# Kabuto

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kabuto). An NVD keyword search returned no exact product CPE during this review. This does not establish that the product has no CVEs; review vendor advisories and later NVD enrichment.

## Application brief

Kabuto is a repair-shop endpoint agent from RepairTech Solutions. The vendor documentation shows customer-specific installers, alert triggers, and a client runner under the RepairTech Kabuto program directory. The dashboard can invoke actions or open a remote session through configured integrations; this card concerns the installed client, not every external tool a shop might launch.

## Endpoint footprint

**Windows processes and executables**

- `Kabuto.App.Runner.exe` — Kabuto client runner documented for alert simulation. ([first party](https://www.repairtechsolutions.com/documentation/kabuto/)).
- `KabutoSetup.exe` — Customer-specific deployment installer; not a resident agent. ([first party](https://www.repairtechsolutions.com/documentation/kabuto/)); context only.

**Windows folders and paths**

- `C:\Program Files\RepairTech\Kabuto\Kabuto.App.Runner.exe` — Vendor-documented default runner path. ([first party](https://www.repairtechsolutions.com/documentation/kabuto/)).
- `C:\Program Files (x86)\Kabuto` — Alternate installer-supplied root, depending on OS and parameters. ([first party](https://www.repairtechsolutions.com/documentation/kabuto/)); context only.

The installer accepts a custom install path, so the documented Program Files path is a precise default-case hunt, not exhaustive coverage. `KabutoSetup.exe` is installer context and is excluded from resident-process detections. The runner may operate headlessly after customer enrollment.

## Operating system support

- **Windows:** Kabuto client installed on a customer PC and associated with a repair-shop account. ([first party](https://www.repairtechsolutions.com/documentation/kabuto/)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

Kabuto uses an online dashboard and account-specific device enrollment. The bare product website is insufficient to identify agent traffic, and a fixed SaaS destination was not verified in the sources reviewed. Confirm tenant hostnames and outbound connections from the runner before adding network rules.

**Reviewed hostname leads**

- `kabuto.io` — Publisher product domain in LOLRMM; not verified as a fixed client check-in endpoint. ([third party](https://lolrmm.io/tools/kabuto/)); context only.

## Signing certificates

A product-wide Kabuto signer subject and full certificate were not verified. Examine the local runner and installer signatures separately; a repair-shop-branded installer can differ from the underlying agent publisher.

## Company and iconography

RepairTech Solutions publishes Kabuto and the official documentation and logo. Its repair-shop branding emphasizes proactive service and customer recurring support. A reliable incorporation year and country for the contracting entity were not established in this review.

## Analyst notes

Link the runner process to the repair provider, customer ID, install path and dashboard enrollment. Alert simulation can deliberately trigger events. For suspicious use, examine the installer origin, scripted tasks and any remote support handoff rather than inferring activity solely from a Kabuto binary name.

## TPRM intake considerations

Ask the repair provider which client actions are remote-executable, whether customer approval or MFA is required, how shop technicians are partitioned across customers, and what system inventory is collected. Request update-signing, script controls, alert retention, session audit export, subcontractor access and clean uninstall/revocation procedures.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:38:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/kabuto/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Kabuto product documentation and installer flags](https://www.repairtechsolutions.com/documentation/kabuto/) (first party)
