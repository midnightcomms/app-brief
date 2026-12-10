---
title: CylancePROTECT / Aurora Protect Desktop
slug: cylanceprotect-aurora-protect
category: endpoint-security
summary: Arctic Wolf Aurora Protect Desktop prevention agent, formerly BlackBerry CylancePROTECT.
vendor: Arctic Wolf / Cylance
website: https://arcticwolf.com/solutions/aurora-endpoint-security/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:01:32Z'
supported_os:
- name: Windows
  scope: Aurora Protect Desktop / CylancePROTECT Windows agent.
  source: https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/set-up-aurora-protect-desktop/device-policy-settings/device-policy-malware-protection-settings
  source_party: first-party
- name: macOS
  scope: Aurora Protect Desktop / CylancePROTECT Mac agent.
  source: https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/setting-up-aurora-protect-desktop/installing-the-aurora-protect-desktop-agent-for-macos/install-the-aurora-protect-desktop-agent-for-macos
  source_party: first-party
- name: Linux
  scope: Aurora Protect Desktop / CylancePROTECT Linux agent.
  source: https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/set-up-aurora-protect-desktop/device-policy-settings/device-policy-malware-protection-settings
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: CylanceSvc.exe
    role: Windows Aurora Protect Desktop background protection service.
    source: https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/set-up-aurora-protect-desktop/device-policy-settings/device-policy-malware-protection-settings
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\Cylance\Desktop\
    role: Windows Cylance/Aurora Protect Desktop install root.
    source: https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/set-up-aurora-protect-desktop/device-policy-settings/device-policy-malware-protection-settings
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: CylanceUI
      role: Mac Aurora Protect Desktop executable; background scan command.
      source: https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/set-up-aurora-protect-desktop/device-policy-settings/device-policy-malware-protection-settings
      source_party: first-party
      detect: true
    paths:
    - value: /Applications/Cylance/CylanceUI.app/Contents/MacOS/CylanceUI
      role: Vendor-documented Mac background scan executable.
      source: https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/set-up-aurora-protect-desktop/device-policy-settings/device-policy-malware-protection-settings
      source_party: first-party
      detect: true
  Linux:
    processes:
    - value: Cylance
      role: Linux Aurora Protect Desktop executable, case-sensitive.
      source: https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/set-up-aurora-protect-desktop/device-policy-settings/device-policy-malware-protection-settings
      source_party: first-party
      detect: true
    paths:
    - value: /opt/cylance/desktop/Cylance
      role: Vendor-documented Linux protection executable.
      source: https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/set-up-aurora-protect-desktop/device-policy-settings/device-policy-malware-protection-settings
      source_party: first-party
      detect: true
recent_research: []
---

# CylancePROTECT / Aurora Protect Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CylancePROTECT%20/%20Aurora%20Protect%20Desktop). No exact current Aurora Protect Desktop CPE was established. Historical BlackBerry CylancePROTECT records need version and ownership review before mapping.

## Application brief

CylancePROTECT is now sold as Arctic Wolf Aurora Protect Desktop. Arctic Wolf’s [Mac installer guide](https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/setting-up-aurora-protect-desktop/installing-the-aurora-protect-desktop-agent-for-macos/install-the-aurora-protect-desktop-agent-for-macos) still instructs customers to select **CylancePROTECT** in the deployment console. These are one installed protection lineage, not separate cards. Aurora Focus/Optics is a different response module.

## Endpoint footprint

The [vendor malware-protection policy page](https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/set-up-aurora-protect-desktop/device-policy-settings/device-policy-malware-protection-settings) gives exact OS-specific background-scan commands: Windows `C:\Program Files\Cylance\Desktop\CylanceSvc.exe`, Mac `/Applications/Cylance/CylanceUI.app/Contents/MacOS/CylanceUI`, and Linux `/opt/cylance/desktop/Cylance`. These are executable identities; a background scan command does not imply the service always runs with that argument. Validate enrollment and active protection policy. Reviewed 2026-12-10T16:01:32Z UTC.

## Network telemetry

Aurora Protect uses region-specific cloud services. The [first-party network prerequisites](https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/prerequisites/aurora-endpoint-security-network) list FQDN sets by region; use the deployment region rather than a worldwide wildcard or generic Arctic Wolf web traffic.

## Signing certificates

Arctic Wolf’s [Mac configuration requirements](https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-endpoint-security-setup-guide/setting-up-aurora-protect-desktop/installing-the-aurora-protect-desktop-agent-for-macos/install-the-aurora-protect-desktop-agent-for-macos/aurora-protect-desktop-configuration-requirements-for-macos-and-later) give Apple Team ID **6ENJ69K633** for Cylance. Its [troubleshooting page](https://docs.arcticwolf.com/en/aurora-endpoint-security/aurora-endpoint-security-setup/aurora-protect-desktop-upgrade/upgrade-the-aurora-protect-agent-to-version-3.x/troubleshoot-aurora-protect-agent-3.x) explicitly calls the extension signed by **Cylance, Inc.** Current Windows leaf certificate was not verified.

## Company and iconography

[BlackBerry’s acquisition fact sheet](https://www.blackberry.com/content/dam/blackberry-com/Documents/pdf/investors/BlackBerry-acquisition-of-Cylance-Fact-Sheet.pdf#page=1) dates Cylance founding to 2012 in the United States. [Arctic Wolf completed its acquisition in 2025](https://arcticwolf.com/resources/press-releases/arctic-wolf-and-blackberry-announce-closing-of-acquisition-for-cylance/). The current Aurora product page uses Arctic Wolf blue branding, while endpoint package iconography can retain Cylance.

## Analyst notes

Do not equate Aurora Protect with Aurora Focus/Optics. Exact Windows/Mac/Linux paths are product-specific. Confirm tenant and policy; old Cylance names are legitimate package lineage.

## TPRM intake considerations

**Potential risk.** The agent can quarantine executables and upload samples. Console permissions, cloud region, and system extension approval are material to endpoint and data risk.

**Questions and evidence to request.** Request Aurora modules and license, client versions by OS, tenant region and approved FQDNs, sample upload and retention, response roles/MFA/audit, Mac Team ID/extension profile, Linux distribution support, update validation, and removal.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:01:32Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
