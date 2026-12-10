---
title: F-Secure Total
slug: f-secure-total
category: endpoint-security
summary: Consumer security bundle combining device protection, scam defense, VPN, password vault, and identity monitoring.
vendor: F-Secure Corporation
website: https://www.f-secure.com/en/total
updated: '2026-12-10'
updated_utc: '2026-12-10T16:27:51Z'
supported_os:
- name: Windows
  scope: F-Secure app with Total entitlement; protection engine and feature set vary by version and subscription.
  source: https://www.f-secure.com/en/total
  source_party: first-party
- name: macOS
  scope: F-Secure Total for Mac with Mac-specific protection and privacy components.
  source: https://www.f-secure.com/en/total
  source_party: first-party
- name: Android
  scope: Separate F-Secure mobile app under Total subscription.
  source: https://www.f-secure.com/en/total
  source_party: first-party
- name: iOS
  scope: Separate iOS app and feature set under Total subscription.
  source: https://www.f-secure.com/en/total
  source_party: first-party
indicators:
  binaries:
  - value: endpointprotection.exe
    role: Avira-powered Windows protection engine observed in F-Secure 26.6; require F-Secure Total path to distinguish standalone Avira and OEM installations.
    source: https://community.f-secure.com/en/discussion/130102/severe-slowdown-of-nas-synology-access-with-f-secure-is-running-exclusion-path-ignored
    source_party: third-party
  - value: fshoster64.exe
    role: F-Secure plugin host in Total installations; historic and OEM packages have variants, so this is contextual.
    source: https://community.f-secure.com/en/discussion/127965/amazon-aws-and-f-secure/p2
    source_party: third-party
    detect: false
  paths:
  - value: 'C:\Program Files\F-Secure\TOTAL\epp\Endpoint Protection SDK\'
    role: Total-branded Windows engine directory observed in F-Secure's community; Program Files (x86) variant exists.
    source: https://community.f-secure.com/en/discussion/129269/endpoint-protection-service/p2
    source_party: third-party
  - value: 'C:\Program Files (x86)\F-Secure\TOTAL\epp\Endpoint Protection SDK\'
    role: Alternate Total-branded Windows engine path; verify local installer version.
    source: https://community.f-secure.com/en/discussion/129644/v25-6-ziggo-safe-online-oem-sentry-temp-folder-consumes-31gb
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: fscbootstrapnative
      role: F-Secure Total Mac browser-extension bridge confirmed by publisher staff in 2024; current 26.x package identity unverified.
      source: https://community.f-secure.com/en/discussion/127664/is-fscbootstrapnative-a-f-secure-process-under-macos
      source_party: first-party
      detect: false
    paths: []
recent_research:
- title: AV-TEST home Windows evaluation — F-Secure Total 26.8 and 26.9
  url: https://www.av-test.org/en/antivirus/home-windows/manufacturer/f-secure/
  published_utc: '2026-10-01'
  scope_note: Independent current Windows Total evaluation; it does not establish Mac or Linux process identifiers.
---

# F-Secure Total

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=F-Secure%20Total). Total is a subscription with multiple optional components and OEM variants; no exact current CPE was verified that maps all supported platforms and features together.

## Application brief

[F-Secure Total](https://www.f-secure.com/en/total) is a consumer subscription for device security, scam protection, privacy VPN, password vault and identity monitoring. The vendor says a user upgrading a recent Internet Security or SAFE subscription may gain Total features in the same installed F-Secure app. Therefore, an endpoint process cannot prove Total entitlement or every optional module. [AV-TEST evaluated Total 26.8 and 26.9](https://www.av-test.org/en/antivirus/home-windows/manufacturer/f-secure/) on Windows in 2026. WithSecure Elements is a separate enterprise product following the corporate split.

## Endpoint footprint

**Windows:** A [2026 F-Secure 26.6 endpoint discussion](https://community.f-secure.com/en/discussion/130102/severe-slowdown-of-nas-synology-access-with-f-secure-is-running-exclusion-path-ignored) identifies `endpointprotection.exe` as an active protection engine. F-Secure's [product community](https://community.f-secure.com/en/discussion/129269/endpoint-protection-service/p2) shows the Total-branded `C:\Program Files\F-Secure\TOTAL\epp\Endpoint Protection SDK\` path; an [alternate Program Files (x86) path](https://community.f-secure.com/en/discussion/129644/v25-6-ziggo-safe-online-oem-sentry-temp-folder-consumes-31gb) is also reported. The path is a version-dependent lead rather than a guaranteed current default. A [Total user report](https://community.f-secure.com/en/discussion/127965/amazon-aws-and-f-secure/p2) names `fshoster64.exe` inside a versioned `FSNifWeb` subfolder; it is kept as context because it also occurs in OEM packages.

**macOS:** The [Total platform matrix](https://www.f-secure.com/en/total) confirms Mac support. In a [2024 Total Mac support discussion](https://community.f-secure.com/en/discussion/127664/is-fscbootstrapnative-a-f-secure-process-under-macos), F-Secure staff confirmed `fscbootstrapnative` as the browser-extension bridge in the then-current 19.x application. It is historical context, not a current 26.x resident protection or entitlement detector. No exact current Mac process/path was verified, so a Mac presence rule still requires a versioned product-scoped install observation.

## Operating system support

The [current Total requirements](https://www.f-secure.com/en/total) list Windows, macOS, Android and iOS; feature availability differs. They do not list Linux for this consumer subscription. F-Secure's historic business Linux products and WithSecure agents are not evidence of Total for Linux.

## Network telemetry

Total's device, scam, VPN, identity and password features can each produce traffic, as described in the [product page](https://www.f-secure.com/en/total). A [vendor community response](https://community.f-secure.com/en/discussion/129346/excessive-dns-query-from-endpointprotection-exe) warns that its firewall sensor can cause monitoring tools to attribute unrelated applications' DNS requests to `endpointprotection.exe`. No destination was verified as unique to Total's installed antivirus component. Verify attribution with path, signed process, packet/proxy telemetry and feature state.

## Signing certificates

The [F-Secure 26.3 Windows installation inventory](https://www.advanceduninstaller.com/F-Secure-16ff37225648e7dfdf328f11132dc747-application.htm) names **F-Secure Corporation** as publisher of the app, while the protection engine is Avira-powered and may have a different binary signer. This page does not establish an Authenticode signer for the detected Total `endpointprotection.exe`, nor a current certificate serial or fingerprint. Review the actual file chain before trusting a signer name.

## Company and iconography

[F-Secure's company history](https://company.f-secure.com/en/careers) dates the business to **1988**; its [sustainability statement](https://company.f-secure.com/i/x/b3cf99da58/f-secure-2024-sustainability-statement.pdf) identifies it as a **Finnish** company. The consumer security company listed separately in 2022 after the enterprise business became WithSecure. The official Total site shows the present F-Secure shield and wordmark. Identify the exact F-Secure or ISP/OEM contracting party in vendor intake because equivalent engines can be sold under partner brands.

## Analyst notes

`endpointprotection.exe` is shared with Avira and can be inside partner products. Require the Total-branded root and installed app/entitlement evidence. A folder hit alone cannot establish protection health; verify running service, subscriptions, updates, exclusions and VPN/identity modules. The observed path variants should be checked against the organization's installer channel.

## TPRM intake considerations

**Potential risk:** privileged endpoint inspection, cloud URL and sample analysis, optional VPN routing, password vault and identity/breach data collection, and ISP/OEM delivery chains. **Intake evidence:** establish the exact seller and publisher entity, OEM branding, component signers, module inventory per OS, region and retention for security telemetry/VPN/identity data, MFA and administrative roles, subprocessors, update process, incident terms, exception controls, export and deletion, and coexistence with business EDR.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:46:24Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [AV-TEST home Windows evaluation — F-Secure Total 26.8 and 26.9](https://www.av-test.org/en/antivirus/home-windows/manufacturer/f-secure/) — October 2026; product efficacy evaluation, not exploitation reporting.

## Sources

- [F-Secure Total product, features and OS support](https://www.f-secure.com/en/total) (First Party)
- [F-Secure 26.6 engine process discussion](https://community.f-secure.com/en/discussion/130102/severe-slowdown-of-nas-synology-access-with-f-secure-is-running-exclusion-path-ignored) (Third Party; user-reported process)
- [Total Windows engine directory](https://community.f-secure.com/en/discussion/129269/endpoint-protection-service/p2) (Third Party; community observation)
- [F-Secure community DNS attribution explanation](https://community.f-secure.com/en/discussion/129346/excessive-dns-query-from-endpointprotection-exe) (First Party; staff response)
- [AV-TEST F-Secure Total 2026 tests](https://www.av-test.org/en/antivirus/home-windows/manufacturer/f-secure/) (Third Party)
- [F-Secure corporate history](https://company.f-secure.com/en/careers) (First Party)
- [Historical Total Mac browser bridge confirmation](https://community.f-secure.com/en/discussion/127664/is-fscbootstrapnative-a-f-secure-process-under-macos) (First Party)
