---
title: Fleet Device Management (fleetd)
slug: fleetd
summary: Cross-platform Fleet endpoint agent for inventory, policy checks, software delivery, scripts, and device management.
vendor: Fleet Device Management Inc.
website: https://fleetdm.com/guides/fleetd-authentication
category: rmm
updated: '2026-12-08'
updated_utc: '2026-12-08T21:59:40Z'
supported_os:
- name: Windows
  scope: Fleetd installs a privileged Orbit service and bundled osquery on supported Windows hosts.
  source: https://fleetdm.com/guides/fleetd-authentication
  source_party: first-party
- name: macOS
  scope: Fleetd runs the Orbit daemon as root on Intel and Apple Silicon Macs; Fleet Desktop is optional.
  source: https://fleetdm.com/guides/fleetd-authentication
  source_party: first-party
- name: Linux
  scope: Fleetd runs Orbit as root on supported x86_64 and arm64 Linux hosts.
  source: https://fleetdm.com/guides/fleetd-authentication
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: orbit.exe
    role: Fleetd Windows service binary; the name also appears in unrelated products, so require the Fleet install path.
    source: https://help.factorialhr.com/gerenciamento-de-dispositivos/sentinelone
    source_party: third-party
  - value: osqueryd.exe
    role: Bundled osquery instrumentation process; not unique to Fleet, so inventory context only.
    source: https://help.factorialhr.com/gerenciamento-de-dispositivos/sentinelone
    source_party: third-party
    detect: false
  paths:
  - value: 'C:\Program Files\Orbit\'
    role: Fleet vendor-documented Windows agent directory; pair it with orbit.exe.
    source: https://fleetdm.com/guides/configure-your-edr-to-allow-fleet
    source_party: first-party
  - value: 'C:\Program Files\Orbit\bin\orbit\orbit.exe'
    role: Observed Windows fleetd service image under the Fleet Orbit directory.
    source: https://help.factorialhr.com/gerenciamento-de-dispositivos/sentinelone
    source_party: third-party
  domains:
  - value: updates.fleetdm.com
    role: Fleetd update service; shared across tenants and insufficient by itself for installation attribution.
    source: https://fleetdm.com/guides/fleetd-authentication
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: orbit
      role: Fleetd daemon; correlate with its /opt/orbit image path.
      source: https://fleetdm.com/guides/fleetd-authentication
      source_party: first-party
    - value: osqueryd
      role: Bundled instrumentation daemon, shared with non-Fleet osquery deployments; context only.
      source: https://fleetdm.com/guides/fleetd-authentication
      source_party: first-party
      detect: false
    paths:
    - value: /opt/orbit/bin/orbit/orbit
      role: Fleetd Orbit executable path on macOS; verify the installed channel and build.
      source: https://fleetdm.com/guides/upgrade-to-fleet-5
      source_party: first-party
    - value: /opt/orbit/
      role: Fleetd installation root; context only without the agent executable.
      source: https://fleetdm.com/guides/configure-your-edr-to-allow-fleet
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: orbit
      role: Fleet 4 daemon process name; Fleet 5 can display the process as fleet.
      source: https://fleetdm.com/guides/upgrade-to-fleet-5
      source_party: first-party
    - value: fleet
      role: Fleet 5 displayed process name; generic name, so use the /opt/orbit path for attribution.
      source: https://fleetdm.com/guides/upgrade-to-fleet-5
      source_party: first-party
      detect: false
    - value: osqueryd
      role: Bundled instrumentation daemon, shared with other osquery installations; context only.
      source: https://fleetdm.com/guides/fleetd-authentication
      source_party: first-party
      detect: false
    paths:
    - value: /opt/orbit/bin/orbit/orbit
      role: Fleetd Orbit executable path on Linux.
      source: https://fleetdm.com/guides/upgrade-to-fleet-5
      source_party: first-party
    - value: /opt/orbit/
      role: Fleetd installation root; context only without the agent executable.
      source: https://fleetdm.com/guides/configure-your-edr-to-allow-fleet
      source_party: first-party
      detect: false
recent_research:
- title: Fleet SAML SSO login as any user via attacker-controlled session store keys
  url: https://github.com/fleetdm/fleet/security/advisories/GHSA-94f5-6j6w-r3rh
  published_utc: '2026-10-30'
  scope_note: Fleet server/control-plane flaw on SAML-enabled installations; the fleetd endpoint binary is not the vulnerable component.
- title: Fleet authentication token comparison used case-insensitive database columns
  url: https://github.com/fleetdm/fleet/security/advisories/GHSA-2r75-q53f-v8px
  published_utc: '2026-10-30'
  scope_note: Fleet server token handling, including invitations and sessions; the fleetd endpoint binary is not independently implicated.
---

# Fleet Device Management (fleetd)

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:fleetdm:fleet:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=fleetdm%20fleet). Fleet platform/server product-family CPE; it is not an agent-only CPE. Assess server advisories against the control plane, not the fleetd endpoint binary.

## Application brief

Fleetd is Fleet Device Management's installed endpoint agent. Its Orbit service runs with SYSTEM privileges on Windows and root on macOS and Linux, starts osquery for device telemetry, and connects to a configured Fleet server for inventory, policy evaluation, software installation, and scripts. Fleet Desktop is an optional user interface, not evidence that every server has a GUI component. Enrollment embeds a Fleet URL and secret in a generated package, then replaces the secret with a node key; confirm enrollment and the management tenant before treating an installed file as active management. [Fleet's authentication design](https://fleetdm.com/guides/fleetd-authentication) documents the components and trust flow.

## Endpoint footprint

**Windows:** `orbit.exe` runs from `C:\Program Files\Orbit\bin\orbit\orbit.exe`; the directory is [vendor documented](https://fleetdm.com/guides/configure-your-edr-to-allow-fleet), and an [independent deployment guide](https://help.factorialhr.com/gerenciamento-de-dispositivos/sentinelone) gives the exact image. Bundled `osqueryd.exe` is context only because osquery is used outside Fleet.

**macOS:** the Orbit daemon runs under `/opt/orbit/bin/orbit/orbit`. Fleet also supports an optional desktop tray app; its presence depends on the generated package. [Fleetd authentication](https://fleetdm.com/guides/fleetd-authentication) and [Fleet 5 migration guidance](https://fleetdm.com/guides/upgrade-to-fleet-5) describe these roles.

**Linux:** `/opt/orbit/bin/orbit/orbit` is the agent image. Fleet 5 may display the process name as `fleet` while older deployments display `orbit`; Fleet explicitly warns that a co-located Fleet server is also named `fleet`, so match the path before attribution. [Fleet 5 migration guidance](https://fleetdm.com/guides/upgrade-to-fleet-5) describes the naming change.

## Network telemetry

Orbit and osquery communicate over HTTPS with the tenant-configured Fleet server. Orbit also requests signed updates from Fleet's update service; `updates.fleetdm.com` is shared and is context only. A destination by itself does not prove enrollment. Correlate process, image path, local node identity, and the authorized Fleet URL. [Fleetd authentication](https://fleetdm.com/guides/fleetd-authentication) describes these flows.

## Signing certificates

Fleet's [EDR guidance](https://fleetdm.com/guides/configure-your-edr-to-allow-fleet) names **Fleet Device Management Inc** as the publisher for signed Fleet binaries. This is a sourced signer name, not a release-specific certificate subject, serial, or fingerprint. Inspect the deployed Windows Authenticode signature and macOS package signature before using signer-based policy.

## Company and iconography

[Fleet's company history](https://fleetdm.com/handbook/company) says Fleet Device Management Inc. was founded in 2020 after the open-source Fleet project began under Kolide in 2016. A [U.S. securities filing](https://www.sec.gov/Archives/edgar/data/1909959/000190995922000001/xslFormDX01/primary_doc.xml) identifies the company as U.S.-based. Fleet uses its own wordmark and an optional Fleet Desktop tray icon; neither icon nor a generic `fleet` process name is an endpoint identity proof.

## Analyst notes

Confirm the package source, Fleet server URL, node enrollment, update channel, and whether MDM or remote script execution is enabled. Fleet 5 changes displayed process names but preserves the `/opt/orbit` installation family. The Windows query requires Fleet's install directory to reduce false positives from unrelated Orbit products. Fleet server CVEs below must be assessed against the server version and configuration, not assumed to affect the installed fleetd agent.

## TPRM intake considerations

Request Fleet hosting model and region, administrative RBAC, SSO/MFA, script approval, software deployment controls, MDM command boundaries, enroll-secret rotation, device node-key protection, update signing and rollback, data collection scope, log retention, subprocessor access, and incident response for a compromised Fleet administrator or server. Verify whether Fleet Premium features, optional Fleet Desktop, and self-hosted update infrastructure are enabled; each changes the data flow and control plane.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T21:59:40Z. NVD CVE virtual-match request for this product family returned HTTP 404 during the 2026-12-08 review. Fleet's project advisories are linked separately, but a complete CPE-associated six-month CVE count was not established. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Fleet SAML SSO login as any user via attacker-controlled session store keys](https://github.com/fleetdm/fleet/security/advisories/GHSA-94f5-6j6w-r3rh) (published 2026-10-30 UTC). This affects configured Fleet server SAML flows and could grant global administrative control; it does not identify a fleetd endpoint agent flaw.
- [Fleet authentication token comparison used case-insensitive database columns](https://github.com/fleetdm/fleet/security/advisories/GHSA-2r75-q53f-v8px) (published 2026-10-30 UTC). This affects Fleet server token handling; compare the server version and migration status.

## Credits and sources

- [Fleetd authentication and supported platforms](https://fleetdm.com/guides/fleetd-authentication) (First party)
- [Fleet EDR allowlisting](https://fleetdm.com/guides/configure-your-edr-to-allow-fleet) (First party)
- [Fleet 5 migration guidance](https://fleetdm.com/guides/upgrade-to-fleet-5) (First party)
- [Independent Fleet agent path guide](https://help.factorialhr.com/gerenciamento-de-dispositivos/sentinelone) (Third party)
- [Fleet company history](https://fleetdm.com/handbook/company) (First party)
- [U.S. securities filing](https://www.sec.gov/Archives/edgar/data/1909959/000190995922000001/xslFormDX01/primary_doc.xml) (Third party)
- [NVD Fleet CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=fleetdm%20fleet) (Third party)
