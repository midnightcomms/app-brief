---
title: LogMeIn Resolve (GoTo Resolve)
slug: goto-resolve
category: rmm
summary: Remote support and RMM suite with unattended access and endpoint actions.
vendor: GoTo
website: https://www.logmein.com/products/resolve
updated: '2026-12-06'
updated_utc: '2026-12-06T21:14:28Z'
supported_os:
- name: Windows
  scope: Unattended remote access and management scope; feature availability differs by platform.
  source: https://www.logmein.com/products/resolve
  source_party: first-party
- name: macOS
  scope: Unattended host applet installed by a macOS PKG; attended and customer-attended
    applets are separate packages. Intel and Apple Silicon builds are supported.
  source: https://community.goto.com/discussion/326119/what-went-live-this-week-with-logmein-resolve
  source_party: first-party
- name: Android
  scope: Unattended remote access and management scope; feature availability differs by platform.
  source: https://www.logmein.com/products/resolve
  source_party: first-party
indicators:
  binaries:
  - value: GoToResolveService.exe
    role: Windows unattended host or service component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: GoToResolveUnattended.exe
    role: Windows unattended host or service component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: GoToResolveRemoteControl.exe
    role: Windows unattended host or service component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: GoToResolveTerminal.exe
    role: Windows unattended host or service component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths:
  - value: C:\Program Files\GoTo Resolve Unattended\
    role: Unattended host install directory
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: C:\Program Files (x86)\GoTo Resolve Unattended\
    role: x86 unattended host directory
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  domains: []
  certificates:
  - subject: CN=GoTo Technologies USA\, LLC,O=GoTo Technologies USA\, LLC,L=Boston,ST=Massachusetts,C=US,2.5.4.5=5984112,2.5.4.15=Private
      Organization,1.3.6.1.4.1.311.60.2.1.2=Delaware,1.3.6.1.4.1.311.60.2.1.3=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\, Inc.,C=US
    serial: EAD3A3FFA70C0A20AE2368189935153
    sha256: E1CE3E36056006F8B8CDB33AF5380A4F7A3058ADBDB2BDD69648B07079DFB700
    valid_to: '2028-08-22'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - subject: CN=GoTo Technologies USA\, LLC,O=GoTo Technologies USA\, LLC,L=Boston,ST=Massachusetts,C=US,2.5.4.5=5984112,2.5.4.15=Private
      Organization,1.3.6.1.4.1.311.60.2.1.2=Delaware,1.3.6.1.4.1.311.60.2.1.3=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\, Inc.,C=US
    serial: E0C8767BB2D4FEFC2D617DF11CE1B89
    sha256: B3F972AD3A7C4F1DBC300675475FAF751E0E61F6D3760286146DCABBF45BF76A
    valid_to: '2027-05-12'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Library/Application Support/GoToResolveUnattended/
      role: Parent directory of versioned unattended-agent bundles observed in a
        macOS MDM install log; context only because installer layout can change
      source: https://community.goto.com/discussion/325822/latest-mdm-install-of-unattended-agent-not-connecting-to-console
      source_party: third-party
      detect: false
recent_research:
- title: 'US-First RMM Phishing Campaign: Malware Analysis'
  url: https://any.run/cybersecurity-blog/us-campaign-malware-analysis/
  published_utc: '2026-08-25'
  scope_note: ANY.RUN observed signed GoTo Resolve installers among interchangeable RMM payloads delivered by a phishing campaign.
---

# LogMeIn Resolve (GoTo Resolve)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LogMeIn+Resolve+%28GoTo+Resolve%29). No exact NVD CPE for LogMeIn Resolve or its former GoTo Resolve name was returned by the reviewed search.

## Application brief

LogMeIn Resolve, formerly GoTo Resolve, combines unattended remote support, device monitoring, patching, remote execution, and ticketing. The local Windows component set is broader than the four high-signal host and remote-control names selected for generated searches. [Product information](https://www.logmein.com/products/resolve).

## Endpoint footprint

LOLRMM records the GoToResolveService and Unattended component family plus two install directories. A renamed installer can still produce the normal unattended service names; inspect installer provenance and tenant identity.

For macOS, [GoTo's release note](https://community.goto.com/discussion/326119/what-went-live-this-week-with-logmein-resolve) distinguishes Unattended, Attended, and Customer Attended native applets. A [GoTo staff reply](https://community.goto.com/discussion/299715/macos-unattended-download-pkg-file-bundle-identifier) identifies the historical Unattended bundle ID as `com.goto.resolve-unattended.ui`. A [2026 MDM operator report](https://community.goto.com/discussion/325822/latest-mdm-install-of-unattended-agent-not-connecting-to-console) shows unattended bundles under `/Library/Application Support/GoToResolveUnattended/`, often inside a numeric installation-ID subdirectory; it also shows an unversioned install during troubleshooting. The directory is context only. A current native process image or stable full executable path was not established, so macOS process detections are withheld.

## Network telemetry

Remote sessions and management traffic use service endpoints that may vary by region. Process-attributed network telemetry and signed installer lineage are more reliable than a blanket goto.com domain match.

## Signing certificates

LOLRMM includes DER certificates issued to GoTo Technologies USA, LLC. A valid signer is not an authorization verdict: attackers have distributed legitimate signed Resolve installers for rogue tenants.

## Company and iconography

GoTo markets the product as LogMeIn Resolve. Use its product page for the latest name and iconography. [Company evidence](https://www.logmein.com/products/resolve). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** Unattended access allows remote control without an active user. Require tenant ownership, enrollment approval, MFA, session recording, and access logs. This is a capability-based scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Confirm the contracting entity, hosting model, management tenant, MSP and subcontractor access, supported endpoint groups, and any bundled remote-control products.
- Require MFA or SSO, scoped technician roles, script approval, remote-session controls, audit-log retention and export. Request screenshots or configuration exports from the proposed tenant.
- Map collected inventory, command output, credentials, file-transfer content, and personal data; obtain the DPA, region, retention, subprocessors, and incident-notification terms.
- Ask for current independent assurance evidence with service scope and exceptions, a penetration-test summary, resilience objectives, and evidence of vulnerability remediation.
- Define offboarding: revoke administrators and API tokens, disable remote sessions, remove agents and add-ons, export required logs, and confirm tenant-data deletion.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months:

- [US-First RMM Phishing Campaign: Malware Analysis](https://any.run/cybersecurity-blog/us-campaign-malware-analysis/) — 2026-08-25 UTC. ANY.RUN observed signed GoTo Resolve installers among interchangeable RMM payloads delivered by a phishing campaign.
