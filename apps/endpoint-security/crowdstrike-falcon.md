---
title: CrowdStrike Falcon Sensor
slug: crowdstrike-falcon
category: endpoint-security
summary: Cloud-managed endpoint security sensor for prevention, detection, and response.
vendor: CrowdStrike
website: https://www.crowdstrike.com/platform/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:09:58Z'
supported_os:
- name: Windows
  scope: Endpoint sensor; feature and version support follow the linked vendor requirements.
  source: https://www.crowdstrike.com/en-gb/products/faq/
- name: macOS
  scope: Endpoint sensor; feature and version support follow the linked vendor requirements.
  source: https://www.crowdstrike.com/en-gb/products/faq/
- name: Linux
  scope: Endpoint sensor; feature and version support follow the linked vendor requirements.
  source: https://www.crowdstrike.com/en-gb/products/faq/
indicators:
  binaries:
  - value: CSFalconService.exe
    role: Windows application process
    source: https://www.crowdstrike.com/wp-content/uploads/2024/07/Repairing-Falcon-Windows-Sensors-1.pdf
  paths:
  - value: C:\Program Files\CrowdStrike\
    role: Documented Windows application directory
    source: https://www.crowdstrike.com/wp-content/uploads/2024/07/Repairing-Falcon-Windows-Sensors-1.pdf
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: falcond
      role: macOS Falcon sensor daemon identified in a product-specific full-disk-access procedure
      source: https://www.dell.com/support/kbdoc/en-sg/000125501/how-to-grant-full-disk-access-for-the-crowdstrike-falcon-sensor
      source_party: third-party
    paths:
    - value: /Library/CS/falcond
      role: Falcon sensor daemon path in Dell's macOS support procedure; verify the installed sensor version and
        layout
      source: https://www.dell.com/support/kbdoc/en-sg/000125501/how-to-grant-full-disk-access-for-the-crowdstrike-falcon-sensor
      source_party: third-party
  Linux:
    processes:
    - value: falcon-sensor
      role: Linux Falcon Sensor service process checked by CrowdStrike's deployment script
      source: https://github.com/CrowdStrike/falcon-scripts/blob/main/bash/install/falcon-linux-install.sh
      source_party: first-party
    - value: falconctl
      role: Linux sensor configuration CLI, not the resident service
      source: https://github.com/CrowdStrike/falcon-scripts/blob/main/bash/install/falcon-linux-install.sh
      source_party: first-party
      detect: false
    paths:
    - value: /opt/CrowdStrike/falcon-sensor
      role: Product-specific Linux sensor executable path in Duke University's deployment troubleshooting guide
      source: https://oit.duke.edu/help/articles/kb0035319/
      source_party: third-party
    - value: /opt/CrowdStrike/falconctl
      role: Publisher deployment script's configuration CLI path; context only
      source: https://github.com/CrowdStrike/falcon-scripts/blob/main/bash/install/falcon-linux-install.sh
      source_party: first-party
      detect: false
recent_research:
- title: CVE-2026-40058 - Vulnerability Affecting Office Macro Removal in CrowdStrike Falcon Sensor for Windows
  url: https://www.crowdstrike.com/en-us/security-advisories/cve-2026-40058/
  published_utc: '2026-09-15'
  scope_note: CrowdStrike describes a Falcon sensor for Windows vulnerability in Office macro removal; scope depends
    on the relevant policy and sensor version.
---

# CrowdStrike Falcon Sensor

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:crowdstrike:falcon:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Falcon). NVD identifies the Falcon endpoint sensor under the Falcon application family; container-only components are excluded.

## Application brief

[CrowdStrike Falcon Sensor](https://www.crowdstrike.com/platform/) is cloud-managed endpoint security sensor for prevention, detection, and response. The Windows service collects endpoint events and may apply prevention or response policies from the tenant. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

[Dell's Falcon Sensor macOS support procedure](https://www.dell.com/support/kbdoc/en-sg/000125501/how-to-grant-full-disk-access-for-the-crowdstrike-falcon-sensor) identifies `falcond` at `/Library/CS/falcond` for Full Disk Access. This is third-party, product-specific evidence; Dell recommends sensor version 5.22.10306 or later in that procedure. Verify the installed sensor build and path because package layouts can differ. A process-name match is a presence lead, not proof that the observed daemon is genuine.

On Linux, CrowdStrike's [deployment script](https://github.com/CrowdStrike/falcon-scripts/blob/main/bash/install/falcon-linux-install.sh) checks for a running `falcon-sensor` process and calls `/opt/CrowdStrike/falconctl` to read the sensor identity. Duke University's [sensor troubleshooting guide](https://oit.duke.edu/help/articles/kb0035319/) independently names `/opt/CrowdStrike/falcon-sensor` as the installed image. Generated Linux hunts use the sensor process and exact path; the configuration CLI is context only. Verify tenant CID/AID, service state, and current sensor version before treating a path match as effective protection.

The linked technical source identifies `CSFalconService.exe` on Windows. [Review the source](https://www.crowdstrike.com/wp-content/uploads/2024/07/Repairing-Falcon-Windows-Sensors-1.pdf) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\CrowdStrike\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **CrowdStrike** brand. The [official product site](https://www.crowdstrike.com/platform/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Tenant privileges, telemetry retention, and response authority require review because the sensor is deeply integrated. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Process and file telemetry, device identities, alerts, and response artifacts. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [CVE-2026-40058 - Vulnerability Affecting Office Macro Removal in CrowdStrike Falcon Sensor for Windows](https://www.crowdstrike.com/en-us/security-advisories/cve-2026-40058/) — 2026-09-15 UTC. CrowdStrike describes a Falcon sensor for Windows vulnerability in Office macro removal; scope depends on the relevant policy and sensor version.
