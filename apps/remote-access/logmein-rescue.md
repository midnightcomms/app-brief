---
title: LogMeIn Rescue
slug: logmein-rescue
category: remote-access
summary: Attended remote support service that launches a temporary applet on a customer device.
vendor: GoTo
website: https://www.logmeinrescue.com/
first_party_domains: [logmein.com]
updated: '2026-12-05'
updated_utc: '2026-12-05T23:06:58Z'
supported_os:
- name: Windows
  scope: Attended support applet; feature and version support follow the linked vendor requirements.
  source: https://www.logmein.com/products/rescue
- name: macOS
  scope: Attended support applet; feature and version support follow the linked vendor requirements.
  source: https://www.logmein.com/products/rescue
- name: Android
  scope: Mobile support with feature limits; feature and version support follow the linked vendor requirements.
  source: https://www.logmein.com/products/rescue
- name: iOS
  scope: Mobile support with feature limits; feature and version support follow the linked vendor requirements.
  source: https://www.logmein.com/products/rescue
indicators:
  binaries:
  - value: Support-LogMeInRescue.exe
    role: Windows application process
    source: https://secure.logmeinrescue.com/Common/Pdfs/LogMeInRescue_ConnectionGuide.pdf
  paths: []
  domains: []
  certificates: []
recent_research: []
---

# LogMeIn Rescue

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LogMeIn+Rescue). No exact NVD CPE for the LogMeIn Rescue remote-support client was established from the reviewed product searches.

## Application brief

[LogMeIn Rescue](https://www.logmeinrescue.com/) is attended remote support service that launches a temporary applet on a customer device. The support applet grants a technician temporary interactive access after the user initiates or accepts a session. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `Support-LogMeInRescue.exe` on Windows. [Review the source](https://secure.logmeinrescue.com/Common/Pdfs/LogMeInRescue_ConnectionGuide.pdf) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **GoTo** brand. The [official product site](https://www.logmeinrescue.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Unexpected support sessions can expose sensitive screens and files; applet presence is usually session-scoped. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Screen content, chat, diagnostic details, session logs, and transferred files. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
