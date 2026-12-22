---
title: Netskope Client
slug: netskope-client
category: endpoint-security
summary: Traffic-steering endpoint client for Netskope Internet Security, Private Access, and optional data controls.
vendor: Netskope
website: https://www.netskope.com/products/netskope-client
supported_os:
- name: Windows
  scope: Native client; Endpoint DLP may be enabled by tenant policy.
  source: https://docs.netskope.com/en/netskope-client-troubleshooting-guide
  source_party: first-party
- name: macOS
  scope: Native client; Big Sur and later use a system extension rather than the older stAgentSvc launch daemon.
  source: https://docs.netskope.com/en/netskope-client-troubleshooting-guide
  source_party: first-party
- name: Linux
  scope: Native client; capability set differs from Windows and macOS.
  source: https://docs.netskope.com/en/using-netskope-client/
  source_party: first-party
indicators:
  binaries:
  - value: stAgentSvc.exe
    role: Main Windows client service
    source: https://docs.netskope.com/en/symantec-endpoint-protection
    source_party: first-party
  - value: StAgentUI.exe
    role: Windows tray and user interface process
    source: https://docs.netskope.com/en/symantec-endpoint-protection
    source_party: first-party
  paths:
  - value: C:\Program Files\Netskope\STAgent\
    role: 64-bit Windows client program directory
    source: https://docs.netskope.com/en/netskope-client-troubleshooting-guide
    source_party: first-party
  - value: C:\Program Files (x86)\Netskope\STAgent\
    role: 32-bit Windows client program directory
    source: https://docs.netskope.com/jp/en/netskope-help/traffic-steering/netskope-client/netskope-client-command-reference
    source_party: first-party
  - value: C:\ProgramData\Netskope\stagent\
    role: Windows certificates, branding, and logs; context only
    source: https://docs.netskope.com/en/netskope-client-troubleshooting-guide
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: com.netskope.client.Netskope-Client.NetskopeClientMacAppProxy
      role: Big Sur and later network extension process
      source: https://netskope-techdocs.github.io/doc-stage/en/exceptions-for-anti-virus-applications.html
      source_party: first-party
    paths:
    - value: /Applications/Netskope Client.app/Contents/Library/SystemExtensions/com.netskope.client.Netskope-Client.NetskopeClientMacAppProxy.systemextension/Contents/MacOS/com.netskope.client.Netskope-Client.NetskopeClientMacAppProxy
      role: Big Sur and later extension image
      source: https://netskope-techdocs.github.io/doc-stage/en/exceptions-for-anti-virus-applications.html
      source_party: first-party
    - value: /Library/Application Support/Netskope/STAgent/stAgentSvc
      role: Catalina and earlier service binary; legacy context only
      source: https://netskope-techdocs.github.io/doc-stage/en/exceptions-for-anti-virus-applications.html
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Netskope/STAgent/
      role: Client support and diagnostic directory
      source: https://docs.netskope.com/en/netskope-client-troubleshooting-guide
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: stAgentSvc
      role: Linux client service process
      source: https://docs.netskope.com/fr/en/exceptions-for-anti-virus-applications
      source_party: first-party
    paths:
    - value: /opt/netskope/stagent/stAgentSvc
      role: Linux client service image
      source: https://docs.netskope.com/fr/en/exceptions-for-anti-virus-applications
      source_party: first-party
    - value: /opt/netskope/stagent/stAgentApp
      role: Linux client UI executable; context only
      source: https://docs.netskope.com/fr/en/exceptions-for-anti-virus-applications
      source_party: first-party
      detect: false
recent_research:
- title: 'NSKPSA-2025-008: Netskope Client Service Insufficient Access Controls'
  url: https://www.netskope.com/resources/netskope-resources/netskope-security-advisory-nskpsa-2025-008
  published_utc: '2026-06-16'
  scope_note: Windows Netskope Client service DACL and tamper-protection gap below specified patched releases.
updated: '2026-12-22'
updated_utc: '2026-12-22T22:31:03Z'
---

# Netskope Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Netskope%20Client). An exact Netskope Client CPE was not established. A broader Netskope application CPE would not identify the installed endpoint client or its Windows-specific advisory.

## Application brief

[Netskope Client](https://docs.netskope.com/en/using-netskope-client/) is the locally installed traffic steering component for Netskope's cloud security platform. It routes policy-selected web or other traffic through Netskope's forward proxy and can expose Private Access, endpoint DLP, and other tenant-enabled services. [Netskope's platform guide](https://docs.netskope.com/en/using-netskope-client/) distinguishes Windows/macOS capabilities from the smaller Linux set; seeing the client does not prove any particular feature is enabled.

## Endpoint footprint

On Windows, `stAgentSvc.exe` is the service and `StAgentUI.exe` is the user interface. The [client command reference](https://docs.netskope.com/jp/en/netskope-help/traffic-steering/netskope-client/netskope-client-command-reference) and [troubleshooting guide](https://docs.netskope.com/en/netskope-client-troubleshooting-guide) document `C:\Program Files\Netskope\STAgent\` and `C:\Program Files (x86)\Netskope\STAgent\`; the latter may be used by 32-bit package layouts. `C:\ProgramData\Netskope\stagent\` stores support data and is context only.

On macOS Big Sur and later, the [publisher's extension inventory](https://netskope-techdocs.github.io/doc-stage/en/exceptions-for-anti-virus-applications.html) identifies `com.netskope.client.Netskope-Client.NetskopeClientMacAppProxy` inside the Netskope Client app bundle. The same source lists `/Library/Application Support/Netskope/STAgent/stAgentSvc` for Catalina and earlier; it is retained as legacy context and excluded from current presence detections. On Linux, the [publisher's three-platform exclusion list](https://docs.netskope.com/fr/en/exceptions-for-anti-virus-applications) identifies `stAgentSvc` at `/opt/netskope/stagent/stAgentSvc`; `stAgentApp` is a UI component. Check installed release and package variant before attribution.

## Network telemetry

The [publisher's troubleshooting guide](https://docs.netskope.com/en/netskope-client-troubleshooting-guide) describes an SSL tunnel to a geographically selected Netskope gateway and a tenant-specific `gateway-<tenant>.goskope.com` form on TCP 443. A wildcard or one example tenant hostname would overmatch, so no domain is emitted as a fixed indicator. Investigate the actual configured tenant gateway, proxy or DNS record, process association, and device enrollment. The client installs Netskope trust certificates for inspected traffic; review the organization's TLS inspection policy and bypasses.

## Signing certificates

A [third-party Windows package inventory](https://wapt.tranquil.it/store/en/details/tis-netskope-client_111.1.0.1994-0_windows_10.0_PROD.wapt) observed `netSkope Inc` as the verified signer of a 2024 `stAgentSvc.exe` build. This is signer-name evidence for that build only; no current certificate serial, chain, or fingerprint was established. Compare signer and file hash on the actual endpoint. The macOS and Linux signing identities remain unverified here.

## Company and iconography

[Netskope's investor FAQ](https://investors.netskope.com/shareholder-services/investor-faqs) dates its founding to 2012 and locates its headquarters in Santa Clara, California. Its [2026 filing](https://investors.netskope.com/static-files/54a65179-cc5a-430a-a084-38ce61f283ac) identifies Netskope, Inc. as a Delaware corporation. The app's menu-bar or system-tray icon is an operational presence clue, including a possible hidden-client deployment; use the [official client page](https://docs.netskope.com/en/using-netskope-client/) for current visual identity rather than trusting a copied icon.

## Analyst notes

Verify the tenant, gateway, steering policy, installed release, signer, and whether Private Access or endpoint DLP is actually enabled. A copied filename or icon alone does not establish a legitimate client or authorized tenant connection.

## TPRM intake considerations

**Potential risk.** TLS interception and traffic steering can expose browsing data and, when enabled, private application flows or inspected content to the vendor's cloud. Administrative bypass policies and tenant privileges determine the actual exposure.

**Questions and evidence to request.** Confirm contracted modules, data classes and regions, certificate deployment and rotation, logging retention, subprocessors, incident notification, tenant administrator MFA/SSO, split-tunnel exceptions, update cadence, and uninstall or offboarding procedures. Request a policy export and network architecture that identify which endpoints and applications are steered.

## CVEs published in the past six months

**Verified NVD product mentions: at least 5.** These CVEs were published from 2026-06-22 through 2026-12-22 UTC and mention this product explicitly; checked 2026-12-22T22:30:57Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-15707](https://nvd.nist.gov/vuln/detail/CVE-2026-15707) | 2026-11-16 | An uncontrolled OpenSSL configuration search path in Windows Netskope Client stAgentSvc.exe and optional Endpoint DLP epdlp.exe can allow a local attacker to execute code as SYSTEM after placing a crafted configuration file. | 8.5 (v4.0, HIGH) |
| [CVE-2026-12254](https://nvd.nist.gov/vuln/detail/CVE-2026-12254) | 2026-10-19 | Netskope Client NSClient can leave a captive portal open after changing networks, creating an opportunity for rogue-access-point abuse or data exfiltration. | 6.4 (v4.0, MEDIUM) |
| [CVE-2026-15710](https://nvd.nist.gov/vuln/detail/CVE-2026-15710) | 2026-09-11 | The Windows Netskope Client Endpoint DLP driver epdlpdrv.sys can return uninitialized kernel memory to a local unprivileged process through an insufficiently validated communication channel. | 6.8 (v4.0, MEDIUM) |
| [CVE-2026-16174](https://nvd.nist.gov/vuln/detail/CVE-2026-16174) | 2026-09-10 | A privileged local user can send a crafted message to the Windows Netskope Client Endpoint DLP process, causing an integer overflow and possible denial of service, code execution or privilege escalation. | 8.7 (v4.0, HIGH) |
| [CVE-2026-16172](https://nvd.nist.gov/vuln/detail/CVE-2026-16172) | 2026-09-10 | A crafted local message can trigger an out-of-bounds heap read in the Netskope Client Endpoint DLP service, potentially interrupting DLP enforcement and exposing memory layout information. | 6.0 (v4.0, MEDIUM) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [NSKPSA-2025-008: Netskope Client Service Insufficient Access Controls](https://www.netskope.com/resources/netskope-resources/netskope-security-advisory-nskpsa-2025-008) — 2026-06-16 UTC. Windows Netskope Client service DACL and tamper-protection gap below specified patched releases.
