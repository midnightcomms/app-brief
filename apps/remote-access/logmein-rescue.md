---
title: LogMeIn Rescue
slug: logmein-rescue
category: remote-access
summary: Attended remote support service that launches a temporary applet on a customer
  device.
vendor: GoTo
website: https://www.logmeinrescue.com/
first_party_domains:
- logmein.com
updated: '2026-12-06'
updated_utc: '2026-12-06T21:14:28Z'
supported_os:
- name: Windows
  scope: Attended support applet; feature and version support follow the linked vendor
    requirements.
  source: https://www.logmein.com/products/rescue
- name: macOS
  scope: Session-scoped attended customer applet, downloaded by the user and normally
    removed after the session; separate from the installed technician console.
  source: https://secure.logmeinrescue.com/welcome/Documents/Pdfs/LogMeInRescue_ConnectionGuide.pdf
  source_party: first-party
- name: Android
  scope: Mobile support with feature limits; feature and version support follow the
    linked vendor requirements.
  source: https://www.logmein.com/products/rescue
- name: iOS
  scope: Mobile support with feature limits; feature and version support follow the
    linked vendor requirements.
  source: https://www.logmein.com/products/rescue
indicators:
  binaries:
  - value: Support-LogMeInRescue.exe
    role: Windows application process
    source: https://secure.logmeinrescue.com/Common/Pdfs/LogMeInRescue_ConnectionGuide.pdf
  paths: []
  domains: []
  certificates:
  - subject: CN=GoTo Technologies USA\, LLC,O=GoTo Technologies USA\, LLC,L=Boston,ST=Massachusetts,C=US,2.5.4.5=5984112,2.5.4.15=Private
      Organization,1.3.6.1.4.1.311.60.2.1.2=Delaware,1.3.6.1.4.1.311.60.2.1.3=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\,
      Inc.,C=US
    serial: EAD3A3FFA70C0A20AE2368189935153
    sha256: E1CE3E36056006F8B8CDB33AF5380A4F7A3058ADBDB2BDD69648B07079DFB700
    valid_to: '2028-08-22'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - subject: CN=GoTo Technologies USA\, LLC,O=GoTo Technologies USA\, LLC,L=Boston,ST=Massachusetts,C=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\,
      Inc.,C=US
    serial: C0BD374FB1DDA0EF717161A651929D1
    sha256: 461FBF15504005C560B524C48BDE4352359F9F6F119188C129F7078D240185E9
    valid_to: '2027-05-11'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: Support-LogMeInRescue
      role: Customer applet executable observed inside a macOS app bundle; session
        download name and placement can vary, so context only
      source: https://community.goto.com/discussion/289499/unable-to-open-logmein-rescue-applet
      source_party: third-party
      detect: false
    paths: []
recent_research: []
---

# LogMeIn Rescue

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LogMeIn+Rescue). No exact NVD CPE for the LogMeIn Rescue remote-support client was established from the reviewed product searches.

## Application brief

[LogMeIn Rescue](https://www.logmeinrescue.com/) is attended remote support service that launches a temporary applet on a customer device. The support applet grants a technician temporary interactive access after the user initiates or accepts a session. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `Support-LogMeInRescue.exe` on Windows. [Review the source](https://secure.logmeinrescue.com/Common/Pdfs/LogMeInRescue_ConnectionGuide.pdf) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

For macOS, the [vendor's connection guide](https://secure.logmeinrescue.com/welcome/Documents/Pdfs/LogMeInRescue_ConnectionGuide.pdf) describes a customer applet launched from Downloads and automatically removed when the session ends. A [third-party support guide](https://its.uiowa.edu/services/installing-logmein-rescue-support-personal-devices) identifies the downloaded item as `Support-LogMeInRescue`, and a [customer's applet report](https://community.goto.com/discussion/289499/unable-to-open-logmein-rescue-applet) identifies a same-named Unix executable inside the bundle. The latter is a historical version observation. Download location and app bundle suffix can vary by session and browser, so no fixed path is asserted. The installed macOS technician console is a separate product role and is excluded from this applet inventory.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

[LOLRMM's third-party signing observations](https://lolrmm.io/api/rmm_tools.json) include DER-encoded certificates associated with LogMeIn Rescue. Their subjects, issuers, serials, SHA-256 fingerprints, and expiration dates are shown below. These are sampled file observations, not a permanent allowlist; compare the certificate on the observed binary and its tenant context.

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
