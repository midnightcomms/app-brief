---
title: Instant Housecall
slug: instant-housecall
vendor: Instant Housecall Inc.
website: https://instanthousecall.com/
summary: Remote support product with a Windows support host and customer session client.
category: rmm
supported_os:
- name: Windows
  scope: Reviewed Windows support executables; installation layout varies by support
    session and edition.
  source: https://lolrmm.io/tools/instant-housecall/
  source_party: third-party
- name: macOS
  scope: Publisher describes Mac support; no current macOS process or installed path
    was verified.
  source: https://ca.linkedin.com/company/instant-housecall
  source_party: third-party
indicators:
  binaries:
  - value: hsloader.exe
    role: Windows support-session loader
    source: https://lolrmm.io/tools/instant-housecall/
    source_party: third-party
    detect: true
  - value: ihcserver.exe
    role: Windows support host
    source: https://lolrmm.io/tools/instant-housecall/
    source_party: third-party
    detect: true
  - value: instanthousecall.exe
    role: Windows support application
    source: https://lolrmm.io/tools/instant-housecall/
    source_party: third-party
    detect: true
  paths: []
  domains:
  - value: secure.instanthousecall.com
    role: Documented support-service hostname; corroborate with endpoint process
    source: https://lolrmm.io/tools/instant-housecall/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
---

# Instant Housecall

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Instant%20Housecall). No exact current endpoint-product CPE was established during this review.

## Application brief

Instant Housecall supplies attended and unattended remote support sessions for service providers. The reviewed LOLRMM record identifies three Windows executables and vendor-controlled service hostnames, but it does not establish a fixed installation directory or distinguish every edition. [Product site](https://instanthousecall.com/).

## Endpoint footprint

Windows names from the third-party LOLRMM census are scoped to its reviewed artifacts, not a guaranteed current install set. The publisher describes Mac support, but a product-specific macOS executable and path remain a research gap.

**Windows executable names:** `hsloader.exe`, `ihcserver.exe`, `instanthousecall.exe`.  **Network hostnames:** `secure.instanthousecall.com` (context).

## Operating system support

- **Windows:** Reviewed Windows support executables; installation layout varies by support session and edition. ([source](https://lolrmm.io/tools/instant-housecall/); third-party).
- **macOS:** Publisher describes Mac support; no current macOS process or installed path was verified. ([source](https://ca.linkedin.com/company/instant-housecall); third-party).

## Network telemetry

The census lists `secure.instanthousecall.com` and wildcard Instant Housecall domains. The exact hostname is context only until it can be tied to a support process; no universal port or tenant endpoint was verified.

## Signing certificates

LOLRMM reports a historical Instant Housecall signer on selected samples and an unrelated Symantec signer on a bundled component. No current, product-scoped code-signing certificate was established; do not use the Symantec identity as this product's signer.

## Company and iconography

[Instant Housecall's company profile](https://ca.linkedin.com/company/instant-housecall) describes a Canadian remote-support business founded in 2007. This third-party profile also supplies the company visual identity; verify current contracting entity during intake.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

The technician-controlled support host can expose screens, files, and user interaction. Establish how consent, unattended access, technician identity, customer notification, session recording, and session termination work for the chosen edition.

**Intake evidence requests**

- Show the managed endpoint installer, exact version, signer, and update provenance.
- Document remote-access authorization, roles, session audit logs, and retention.
- Explain data collected from endpoints, transfer destinations, residency, and deletion.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:08:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or malware research published in the past six months was verified in this review. This is a research gap, not evidence of no abuse.

## Credits and sources

- [https://lolrmm.io/tools/instant-housecall/](https://lolrmm.io/tools/instant-housecall/) (Third party)
- [https://ca.linkedin.com/company/instant-housecall](https://ca.linkedin.com/company/instant-housecall) (Third party)
- [https://instanthousecall.com/](https://instanthousecall.com/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Instant%20Housecall](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Instant%20Housecall) (Third party)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party)
