---
title: BeyondTrust Endpoint Privilege Management
slug: beyondtrust-endpoint-privilege-management
category: endpoint-security
summary: BeyondTrust EPM for Windows and Mac, using the Defendpoint agent to enforce least privilege and application
  control.
vendor: BeyondTrust
website: https://www.beyondtrust.com/products/endpoint-privilege-management/features/windows-mac
supported_os:
- name: Windows
  scope: EPM Windows agent; managed by EPM Cloud or BeyondInsight.
  source: https://docs.beyondtrust.com/epm-wm/v26.1/docs/beyondinsight-and-epm-installation-guide
  source_party: first-party
- name: macOS
  scope: EPM Mac client with system extension and Defendpoint daemon.
  source: https://docs.beyondtrust.com/epm-wm/docs/gpo-pm-mac-client-installation
  source_party: first-party
indicators:
  binaries:
  - value: DefendpointService.exe
    role: Windows Defendpoint agent service
    source: https://docs.beyondtrust.com/epm-wm/v25.5/docs/epolicy-orchestrator-epo-installation-guide
    source_party: first-party
  - value: EndpointUtility.exe
    role: On-demand Windows diagnostic and policy tool
    source: https://docs.beyondtrust.com/epm-wm/v26.1/docs/beyondinsight-and-epm-installation-guide
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Avecto\Privilege Guard Client\DefendpointService.exe
    role: Default Windows service image; folder from 26.1 guide and image from 25.5 guide
    source: https://docs.beyondtrust.com/epm-wm/v26.1/docs/beyondinsight-and-epm-installation-guide
    source_party: first-party
  - value: C:\Program Files\Avecto\Privilege Guard Client\EndpointUtility.exe
    role: On-demand utility, not proof of current service
    source: https://docs.beyondtrust.com/epm-wm/v26.1/docs/beyondinsight-and-epm-installation-guide
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: defendpointd
      role: macOS EPM policy daemon
      source: https://docs.beyondtrust.com/epm-wm/v25.5/docs/gpo-macos-policies
      source_party: first-party
    paths:
    - value: /Library/Application Support/Avecto/Defendpoint/defendpoint.plist
      role: Mac client configuration file; context only
      source: https://docs.beyondtrust.com/epm-wm/v25.5/docs/gpo-macos-policies
      source_party: first-party
      detect: false
    - value: /usr/local/libexec/Avecto/Defendpoint/1.0/uninstall.sh
      role: Publisher-confirmed installed uninstaller; context only
      source: https://docs.beyondtrust.com/epm-wm/docs/gpo-pm-mac-client-installation
      source_party: first-party
      detect: false
recent_research:
- title: 'BT26-04: Windows Endpoint Privilege Management local privilege escalation flaws'
  url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-04
  published_utc: '2026-08-17'
  scope_note: Publisher advisory names two Windows-deployment CVEs; Mac client is not listed as affected.
updated: '2026-12-10'
updated_utc: '2026-12-10T15:55:48Z'
---

# BeyondTrust Endpoint Privilege Management

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=BeyondTrust%20Endpoint%20Privilege%20Management). A Windows-only Privilege Management CPE exists for historical versions, but a current Windows-and-Mac family CPE was not established. The two publisher-advisory CVEs are scoped only to Windows deployments.

## Application brief

[BeyondTrust Endpoint Privilege Management](https://www.beyondtrust.com/products/endpoint-privilege-management/features/windows-mac) gives administrators policy control over local elevation, application launch, and privileged activity. This brief is for the Windows and Mac EPM endpoint client. BeyondTrust Privilege Management for Unix & Linux is a separate product family, and the EPM agent is not the Remote Support or Privileged Remote Access client.

## Endpoint footprint

[BeyondTrust's EPM guide](https://docs.beyondtrust.com/epm-wm/v26.1/docs/beyondinsight-and-epm-installation-guide) states that `C:\Program Files\Avecto\Privilege Guard Client` is the default Windows installation directory. Its [ePO integration instructions](https://docs.beyondtrust.com/epm-wm/v25.5/docs/epolicy-orchestrator-epo-installation-guide) identify `DefendpointService.exe` as the service process. The combined full path is an inferred default layout from those two publisher facts; confirm it on the installed version. `EndpointUtility.exe` is an on-demand diagnostic and policy tool in the default folder, not a persistent service. On macOS, the [publisher's policy documentation](https://docs.beyondtrust.com/epm-wm/v25.5/docs/gpo-macos-policies) names `defendpointd` and `/Library/Application Support/Avecto/Defendpoint/defendpoint.plist`; the [Mac install guide](https://docs.beyondtrust.com/epm-wm/docs/gpo-pm-mac-client-installation) gives the `/usr/local/libexec/Avecto/Defendpoint/1.0/` directory through its uninstaller. No current full Mac daemon image path was verified; the process is the active Mac indicator.

## Network telemetry

EPM can use an organization-specific BeyondInsight event server or EPM Cloud deployment. The [26.1 installation guide](https://docs.beyondtrust.com/epm-wm/v26.1/docs/beyondinsight-and-epm-installation-guide) documents configured `BEYONDINSIGHTURL`, client certificates, policy updates, and connection testing. Hunt against the tenant's configured address and agent certificate, correlated with Defendpoint service activity. Broad BeyondTrust web traffic is not evidence of the endpoint agent.

## Signing certificates

A [historical third-party `DefendpointService.exe` sample](https://www.herdprotect.com/defendpointservice.exe-1ce202f88862bc51effebafcd4e44509eb83ffd8.aspx) names `Avecto` as a signer for an older build. Avecto was acquired and its name persists in paths; the sample is not a current certificate claim. No current Windows certificate fingerprint, Mac Team ID, or complete serial was verified. Inspect installed packages before issuing signer-only detections.

## Company and iconography

[BeyondTrust's own history](https://www.beyondtrust.com/blog/entry/a-fresh-look-at-beyondtrust) traces the present organization to Symark, founded in 1985, and says Symark acquired the BeyondTrust-branded Windows privilege business in 2009. That is the corporate-lineage year; it is not the EPM product launch year. The [current product page](https://www.beyondtrust.com/products/endpoint-privilege-management/features/windows-mac) provides the current logo. An endpoint may show policy notifications or an EPM tray icon, but service and package evidence are more reliable.

## Analyst notes

The Avecto folder is a legitimate legacy name in current vendor documentation. Differentiate EPM Cloud, BeyondInsight on-prem, and optional adapters in the deployment record. The August 2026 advisory applies to the Windows deployment before 26.1.2; do not transfer it to Mac or the separate Unix/Linux product.

## TPRM intake considerations

**Potential risk.** The agent sits on the local privilege boundary and can grant, deny, or audit elevated execution. A faulty policy may block business applications or over-grant admin rights, and the management server can become a high-impact control point.

**Questions and evidence to request.** Confirm cloud or on-prem hosting, tenant region, event and command-line collection, policy approval and emergency access, certificate lifecycle, administrator MFA, role separation, anti-tamper controls, agent update schedule, support access, retention, breach notice, and offboarding rollback.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 2.** The publisher's linked advisories assign these CVE IDs in the 2026-06-10 through 2026-12-10 UTC publication window; checked 2026-12-10T15:55:48Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-40145](https://www.beyondtrust.com/trust-center/security-advisories/bt26-04) | 2026-08-17 | Support-utility interaction can bypass anti-tamper under additional local preconditions. [Vendor confirmation](https://www.beyondtrust.com/trust-center/security-advisories/bt26-04) | 7.1 (v4.0, High) |
| [CVE-2026-40144](https://www.beyondtrust.com/trust-center/security-advisories/bt26-04) | 2026-08-17 | Kernel-mode memory corruption may allow a local standard user to escalate privileges. [Vendor confirmation](https://www.beyondtrust.com/trust-center/security-advisories/bt26-04) | 7.3 (v4.0, High) |

## Threat intelligence and security research

Product-specific research and security updates reviewed over the six-month window:

- [BT26-04: Windows Endpoint Privilege Management local privilege escalation flaws](https://www.beyondtrust.com/trust-center/security-advisories/bt26-04) — 2026-08-17 UTC. Publisher advisory names two Windows-deployment CVEs; Mac client is not listed as affected.
