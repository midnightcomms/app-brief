---
title: Jamf Pro
slug: jamf-pro
vendor: Jamf
website: https://www.jamf.com/products/jamf-pro/
summary: Apple fleet management platform with a macOS management framework and optional Remote Assist.
category: rmm
supported_os:
- name: macOS
  scope: Managed Mac receives the Jamf Pro management framework, jamf binary, launch daemons and optional
    Remote Assist.
  source: https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Components_Installed_on_Managed_Computers
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research:
- title: Jamf Pro 11.31.1 Now Available
  url: https://community.jamf.com/release-announcements-177/jamf-pro-11-31-1-now-available-58772
  published_utc: '2026-08-20'
  scope_note: First-party Jamf Pro server security fixes; no direct macOS endpoint-agent applicability
    established.
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jamf%20Pro
  scope_note: Historical Jamf Pro server CPEs exist, but an exact CPE for the current managed-Mac framework
    was not confirmed. Do not use server CPE counts as endpoint-agent CVE counts.
cve_snapshot:
  checked_utc: '2026-12-07T17:06:33Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T17:06:33Z'
platform_indicators:
  macOS:
    processes:
    - value: jamf
      role: Managed-Mac task binary; use the canonical path to avoid matching unrelated executables.
      source: https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Components_Installed_on_Managed_Computers
      source_party: first-party
    - value: JamfDaemon
      role: Background management process described as a JamfDaemon.app component; verify exact process
        image locally.
      source: https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Components_Installed_on_Managed_Computers
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/jamf/bin/jamf
      role: Canonical macOS management task binary path.
      source: https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Components_Installed_on_Managed_Computers
      source_party: first-party
    - value: /usr/local/bin/jamf
      role: Symlink to canonical binary, not a separate installed executable.
      source: https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Components_Installed_on_Managed_Computers
      source_party: first-party
      detect: false
    - value: /Library/Application Support/JAMF/Jamf.app
      role: Management framework app bundle root.
      source: https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Components_Installed_on_Managed_Computers
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/com.jamf.management.daemon.plist
      role: Launch daemon for management framework tasks.
      source: https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Components_Installed_on_Managed_Computers
      source_party: first-party
      detect: false
---

# Jamf Pro

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jamf%20Pro). Historical Jamf Pro server CPEs exist, but an exact CPE for the current managed-Mac framework was not confirmed. Do not use server CPE counts as endpoint-agent CVE counts.

## Application brief

Jamf Pro is an Apple fleet management platform for enrollment, policy, inventory, software delivery and compliance. Its management framework installs locally on managed Macs and performs administrator-assigned tasks. Jamf Remote Assist is an optional session capability with additional components and backend services; a base Jamf Pro enrollment does not prove that an interactive session occurred. The Jamf Pro server can be cloud-hosted or customer-hosted, and this brief focuses on the macOS endpoint framework.

## Endpoint footprint

The current Jamf Pro 11.34 documentation names `/usr/local/jamf/bin/jamf` as the executable used for most managed-Mac tasks and `/usr/local/bin/jamf` as a symlink. It also names `/Library/Application Support/JAMF/Jamf.app`, the `JamfDaemon.app` background component, and `/Library/LaunchDaemons/com.jamf.management.daemon.plist`. The optional Remote Assist components reside in separate JAMF application-support directories. The macOS framework is distinct from iOS/iPadOS MDM management and from Windows/Linux Jamf Pro server installations; no Windows or Linux endpoint agent is claimed.

## Operating system support

- **macOS:** Managed Mac receives the Jamf Pro management framework, jamf binary, launch daemons and optional Remote Assist. ([first-party](https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Components_Installed_on_Managed_Computers)).

## Network telemetry

Managed Macs connect to the configured Jamf Pro server over HTTPS, generally TCP 443 for Jamf Cloud and 8443 for default on-premises deployments. They also use Apple APNs over 5223 or 443 and may fetch packages from configured distribution points. Optional Jamf Remote Assist uses `*.jra.services.jamfcloud.com` on 443. These destinations are environment- or feature-specific; correlate `jamf` execution with the enrolled server URL in `/Library/Preferences/com.jamfsoftware.jamf.plist`, Jamf logs and authorized policy or support activity. No shared hostname is emitted as a generic presence indicator.

## Signing certificates

Jamf documentation describes signed applications, but a current product-specific Developer ID signer and certificate for the exact `jamf` binary were not independently verified in this pass. Inspect the deployed signed bundle and team identifier on a managed Mac before adding a signer-based rule.

## Company and iconography

Jamf was founded in 2002 in the United States, and the publisher reports its origins in Eau Claire, Wisconsin. The Jamf Pro name and blue Jamf wordmark identify the management product; Self Service and Remote Assist can carry separate Jamf icons. Do not infer product presence from an icon alone.

## Analyst notes

The `jamf` binary is often invoked for scheduled check-ins and administrator policies; process execution indicates management activity, not necessarily remote viewing. Inspect agent check-in, script payload, inventory and Jamf Pro audit logs. Jamf Pro 11.31.1 fixed two server-side XSS issues and updated a bundled Spring Framework dependency; those server fixes do not establish vulnerability of the macOS task binary.

## TPRM intake considerations

Request tenant hosting and data residency, administrator SSO/MFA and roles, enrollment ownership, script approval and execution privilege, package source and signing, Remote Assist consent and recording, API token governance, Apple push certificate lifecycle, policy audit and retention, subcontractors, patch SLAs, incident notice and device offboarding. For on-premises deployments, include server exposure, TLS and backup controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:06:33Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Jamf’s [Jamf Pro 11.31.1 release notice](https://community.jamf.com/release-announcements-177/jamf-pro-11-31-1-now-available-58772), published August 20, 2026, reports two server-side XSS fixes and an updated Spring Framework dependency that addresses listed third-party CVEs. It does not show that the managed-Mac agent is affected.

## Sources and credits

- [Jamf Pro 11.34 managed-Mac components](https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Components_Installed_on_Managed_Computers) (first-party)
- [Jamf Pro network ports and optional Remote Assist](https://learn.jamf.com/r/en-US/technical-articles/Network_Ports_Used_by_Jamf_Pro) (first-party)
- [Jamf founding history](https://www.jamf.com/resources/press-releases/jamf-named-in-incs-first-annual-best-led-companies-list/) (first-party)
- [Jamf Pro 11.31.1 security release](https://community.jamf.com/release-announcements-177/jamf-pro-11-31-1-now-available-58772) (first-party)
