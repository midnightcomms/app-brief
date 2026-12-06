---
title: Pulseway
slug: pulseway
category: rmm
summary: Mobile-first RMM for device monitoring, patching, and remote administration.
vendor: Pulseway
website: https://www.pulseway.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:14:28Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.pulseway.com/downloads
  source_party: first-party
- name: macOS
  scope: Installed endpoint agent on macOS 13 or later for current supported releases;
    remote-control components and permissions vary by edition.
  source: https://intercom.help/pulseway/en/articles/12929316-minimum-system-requirements-for-pulseway-agents
  source_party: first-party
- name: Linux
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.pulseway.com/downloads
  source_party: first-party
indicators:
  binaries:
  - value: pcmonitorsrv.exe
    role: Pulseway Windows monitoring service
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: PCMonitorManager.exe
    role: Pulseway Windows manager
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths: []
  domains: []
  certificates:
  - subject: CN=Kaseya Holdings Inc.,O=Kaseya Holdings Inc.,ST=Florida,C=US
    issuer: CN=Sectigo Public Code Signing CA R36,O=Sectigo Limited,C=GB
    serial: 5064ED776C893EEACEDE4B24A6481B5D
    sha256: 0B5A7F1289B12B107B2E9CE66FD554D43BF975205B0F7C5B942AC0C886BADA61
    valid_to: '2026-01-25'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: com.pulseway.PulsewayHelper
      role: Privileged helper reported as a macOS process by a user in 2022;
        historical context only because current agent packaging was not verified
      source: https://forum.pulseway.com/topic/4695-compulsewaypulsewayhelper-on-mac-using-100-cpu-all-the-time-drains-entire-mac-m1-battery-in-less-than-1h-how-to-uninstall-it/
      source_party: third-party
      detect: false
    paths:
    - value: /Library/LaunchDaemons/com.pulseway.PulsewayHelper.plist
      role: Historical macOS helper launch daemon path given by Pulseway staff;
        context only pending current package verification
      source: https://forum.pulseway.com/topic/4695-compulsewaypulsewayhelper-on-mac-using-100-cpu-all-the-time-drains-entire-mac-m1-battery-in-less-than-1h-how-to-uninstall-it/
      source_party: first-party
      detect: false
    - value: /Library/PrivilegedHelperTools/com.pulseway.PulsewayHelper
      role: Historical privileged helper path given by Pulseway staff; context only
        pending current package verification
      source: https://forum.pulseway.com/topic/4695-compulsewaypulsewayhelper-on-mac-using-100-cpu-all-the-time-drains-entire-mac-m1-battery-in-less-than-1h-how-to-uninstall-it/
      source_party: first-party
      detect: false
    - value: /Library/PrivilegedHelperTools/com.pulseway.PulsewayCommandHelper
      role: Historical command helper path given by Pulseway staff; context only
        pending current package verification
      source: https://forum.pulseway.com/topic/4695-compulsewaypulsewayhelper-on-mac-using-100-cpu-all-the-time-drains-entire-mac-m1-battery-in-less-than-1h-how-to-uninstall-it/
      source_party: first-party
      detect: false
recent_research: []
---

# Pulseway

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pulseway). No exact NVD CPE for the Pulseway RMM agent was returned by the reviewed search.

## Application brief

Pulseway uses local agents to monitor Windows, Mac, and Linux devices and allows administrators to run actions from web and mobile interfaces. Its download page enumerates platform-specific agents; mobile operator apps are not the managed endpoint agent. [Product information](https://www.pulseway.com/).

## Endpoint footprint

LOLRMM records pcmonitorsrv.exe and PCMonitorManager.exe. The reviewed sources did not establish one stable executable folder across Pulseway releases, so path detections are withheld.

For macOS, the [current vendor requirements](https://intercom.help/pulseway/en/articles/12929316-minimum-system-requirements-for-pulseway-agents) specify macOS 13 or later, and the [installation guide](https://intercom.help/pulseway/en/articles/1508405-how-to-install-the-pulseway-agent-on-mac-os) describes a customized DMG copied into Applications. A [Pulseway staff response](https://forum.pulseway.com/topic/4695-compulsewaypulsewayhelper-on-mac-using-100-cpu-all-the-time-drains-entire-mac-m1-battery-in-less-than-1h-how-to-uninstall-it/) gives exact helper and launch-daemon paths for a 2022 agent; the same thread includes a user observation of the `com.pulseway.PulsewayHelper` process. They are historical context only. A current agent process image and bundle-relative executable path remain unverified, so no macOS detection is generated from them.

## Network telemetry

Agent traffic is tied to the configured Pulseway service or tenant. The generated network query pivots on the documented service names and reports destinations for local review.

## Signing certificates

The available DER certificate observation names Kaseya Holdings Inc. and has expired; it is historical evidence, not a current signing rule.

## Company and iconography

Pulseway was founded in Dublin in 2011 and is now part of the Kaseya ecosystem. Its official download page and site are the brand references. [Company evidence](https://en.wikipedia.org/wiki/Pulseway). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** Mobile and browser technician access can trigger endpoint actions. Review MFA, device trust, notification settings, delegated roles, and session logs. This is a capability-based scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Confirm the contracting entity, hosting model, management tenant, MSP and subcontractor access, supported endpoint groups, and any bundled remote-control products.
- Require MFA or SSO, scoped technician roles, script approval, remote-session controls, audit-log retention and export. Request screenshots or configuration exports from the proposed tenant.
- Map collected inventory, command output, credentials, file-transfer content, and personal data; obtain the DPA, region, retention, subprocessors, and incident-notification terms.
- Ask for current independent assurance evidence with service scope and exceptions, a penetration-test summary, resilience objectives, and evidence of vulnerability remediation.
- Define offboarding: revoke administrators and API tokens, disable remote sessions, remove agents and add-ons, export required logs, and confirm tenant-data deletion.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
