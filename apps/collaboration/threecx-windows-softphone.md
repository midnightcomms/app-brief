---
title: 3CX Windows Softphone
slug: threecx-windows-softphone
category: collaboration
summary: Native Windows calling client for a provisioned 3CX phone system.
vendor: 3CX
website: https://www.3cx.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: Windows
  scope: Microsoft Store v20 Windows Softphone, product ID 9NW77489NGJ0; the PBX server, old Electron DesktopApp, and mobile clients are separate products.
  source: https://www.3cx.com/blog/releases/v20-preview/
  source_party: first-party
indicators:
  binaries:
  - value: 3CXSoftphone.exe
    role: Native v20 Windows Softphone main executable
    source: https://www.3cx.com/community/threads/3cx-windows-app-sometimes-in-semi-live-state.131363/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\3CXDMCC.3CX_
    role: Version-independent prefix of the observed Microsoft Store package folder; confirm package identity and version
    source: https://www.reddit.com/r/3CX/comments/1gv2mfr/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9NW77489NGJ0
  name: 3CX
  identity_source: https://www.microsoft.com/de-at/p/3cx/9nw77489ngj0
  corroboration_source: https://www.3cx.com/blog/releases/v20-preview/
  scope_note: 3CX explicitly maps this Store ID to its native v20 Windows Softphone; the older DesktopApp and PBX server are separate.
---

# 3CX Windows Softphone

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=3CX%20Windows%20Softphone). No NVD application CPE was established for the native v20 Windows Store Softphone. CPEs and CVEs for the 3CX PBX or older DesktopApp are not inherited.

## Application brief

[3CX's v20 release guidance](https://www.3cx.com/blog/releases/v20-preview/) maps Microsoft Store ID **9NW77489NGJ0** to its new native Windows Softphone. A user provisions it from a 3CX Web Client and uses it for extension calling, contacts, presence, call history, and features permitted by the connected PBX. The [user manual](https://www.3cx.com/user-manual/windows-softphone-app/) describes the calling workflow. This is a client for a tenant or self-hosted 3CX phone system; the softphone process does not by itself identify who controls that system. It is distinct from the older v18 Electron DesktopApp and from the 3CX PBX server.

## Endpoint footprint

A [customer report on the vendor forum](https://www.3cx.com/community/threads/3cx-windows-app-sometimes-in-semi-live-state.131363/) identifies `3CXSoftphone.exe` for the new Windows app. A [third-party crash report](https://www.reddit.com/r/3CX/comments/1gv2mfr/) places that executable in a versioned `C:\Program Files\WindowsApps\3CXDMCC.3CX_<version>_<architecture>__bhm4yemhnd70e\` package. Searches use the package prefix together with the executable, not a fixed version. [3CX troubleshooting](https://www.3cx.com/docs/troubleshoot-softphone/) identifies per-user state under `%LOCALAPPDATA%\Packages\3CXDMCC.3CX_bhm4yemhnd70e\LocalCache\Local\3CXSoftphone`; the beta family can differ. That state folder is an investigation lead, not a unique installation proof.

## Operating system support

This card profiles the **Windows** Store client. The 3CX service has web and mobile clients and other components, but their process and package identities are outside this Store identity.

## Network telemetry

The softphone must communicate with its provisioned 3CX system; its address can be a customer-owned FQDN. No universal softphone-specific destination is asserted. Correlate `DeviceNetworkEvents` for `3CXSoftphone.exe` with the tenant FQDN, certificate, provisioning event, and authorized extension. A connection to a 3CX-hosted or customer-hosted PBX is context for investigation, not automatically suspicious.

## Signing certificates

The Store identifies **3CX Software DMCC** as publisher, but that listing does not establish the leaf signer of the installed executable. No current certificate subject, serial, or fingerprint was verified. Inspect the package signature and `3CXSoftphone.exe` certificate on a known-good installation before creating signer allowlists.

## Company and iconography

[3CX company information](https://www.3cx.com/company/contact/) places its operations in Cyprus; [company background](https://www.3cx.com/company/) dates the business to **2005**. The [official product and Store pages](https://www.3cx.com/user-manual/windows-softphone-app/) show the product's current icon and interface. Contracting may involve a local 3CX partner or hosting provider, so identify the actual PBX operator and legal entity during intake.

## Analyst notes

Verify product ID **9NW77489NGJ0**, package family, version, executable path, file hash, and signature. The widely reported 2023 compromise involved the older 3CX DesktopApp; it must not be inferred from this native v20 Store-client footprint. Keep beta and production packages separate when investigating installation or update events.

## TPRM intake considerations

**Potential risk.** The client handles voice calls, contacts, call metadata, and possibly recordings or CRM-linked information. Its PBX, SIP trunk, hosting partner, and administrator configuration determine where that data flows. A compromised provisioning link or account could redirect calling or expose communications.

**Questions and evidence to request.**

- Record the 3CX edition, PBX hosting model, tenant FQDN, contract owner, reseller or partner, and administrator access model.
- Confirm SSO and MFA coverage, extension provisioning and revocation, call-recording controls, retention, emergency calling, and audit export.
- Obtain patch cadence for the Store client and PBX, signature checks, backup and restore tests, incident notice terms, and supplier/subprocessor inventory.
- Test offboarding of the extension, device registration, cached credentials, contacts, local call history, and any external integrations.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T02:49:19Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security research in the reviewed six-month window was established for this native Windows Store client. Older 3CX DesktopApp coverage is outside this product scope.

## Sources

- [3CX v20 Store-client identity](https://www.3cx.com/blog/releases/v20-preview/) (First party)
- [3CX Windows Softphone manual](https://www.3cx.com/user-manual/windows-softphone-app/) (First party)
- [3CX Softphone troubleshooting and package state](https://www.3cx.com/docs/troubleshoot-softphone/) (First party)
- [3CXSoftphone.exe customer forum observation](https://www.3cx.com/community/threads/3cx-windows-app-sometimes-in-semi-live-state.131363/) (Third party; vendor-hosted forum)
- [WindowsApps package crash observation](https://www.reddit.com/r/3CX/comments/1gv2mfr/) (Third party)
- [3CX company contact](https://www.3cx.com/company/contact/) (First party)
