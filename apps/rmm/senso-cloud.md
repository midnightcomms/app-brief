---
title: Senso.cloud
slug: senso-cloud
vendor: Renato Software Ltd.
website: https://senso.cloud/
summary: School device management and safeguarding client with remote support and classroom controls.
category: rmm
supported_os:
- name: Windows
  scope: Senso 2.0 desktop client; 1.0 deployments may retain older filenames.
  source: https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration
  source_party: first-party
- name: macOS
  scope: Senso 2.0 macOS client deployed through management tools.
  source: https://support.senso.cloud/support/solutions/articles/79000139244-2-0-mac-client-deployment
  source_party: first-party
indicators:
  binaries:
  - value: Senso.Cloud.Client.exe
    role: Windows 2.0 client
    source: https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration
    source_party: first-party
  - value: Senso.Cloud.WindowsService.exe
    role: Windows 2.0 service
    source: https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration
    source_party: first-party
  - value: Senso.Client.Updater.exe
    role: Windows 2.0 updater
    source: https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration
    source_party: first-party
  - value: Senso.Cloud.Launcher.exe
    role: Windows 2.0 launcher
    source: https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration
    source_party: first-party
  - value: SensoClient.exe
    role: Legacy Windows 1.0 client
    source: https://support.senso.cloud/support/solutions/articles/79000116285-antivirus-configuration
    source_party: first-party
    detect: false
  - value: SensoService.exe
    role: Legacy Windows 1.0 service
    source: https://support.senso.cloud/support/solutions/articles/79000116285-antivirus-configuration
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Renato Software\Senso.Cloud.Client\
    role: Windows 2.0 program directory
    source: https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration
    source_party: first-party
  - value: C:\Program Files\Renato\senso.cloud\
    role: Legacy Windows 1.0 program directory
    source: https://support.senso.cloud/support/solutions/articles/79000116285-antivirus-configuration
    source_party: first-party
    detect: false
  domains:
  - value: senso.cloud
    role: Senso platform family; includes browser portal
    source: https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration
    source_party: first-party
    detect: false
  - value: service.signalr.net
    role: Shared Microsoft SignalR endpoint
    source: https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration
    source_party: first-party
    detect: false
  - value: blob.core.windows.net
    role: Shared Azure Blob infrastructure
    source: https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Senso.cloud
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:44:31Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:44:31Z'
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Library/Application Support/SensoClient/SensoClient.app
      role: Vendor macOS 2.0 managed-client bundle
      source: https://support.senso.cloud/support/solutions/articles/79000139244-2-0-mac-client-deployment
      source_party: first-party
---

# Senso.cloud

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Senso.cloud). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

Senso combines school safeguarding, classroom management and endpoint IT controls. The client can collect contextual activity evidence, apply content policies and allow remote support. Version 2.0 changed the Windows file and folder names, so legacy 1.0 indicators are retained only as historical context.

## Endpoint footprint

The current vendor antivirus guide lists `Senso.Cloud.Client.exe`, `Senso.Cloud.WindowsService.exe`, the updater and launcher under `C:\Program Files\Renato Software\Senso.Cloud.Client`. Its 1.0 guide lists `SensoClient.exe` and `SensoService.exe` under a different Renato folder. The vendor macOS deployment guide identifies `/Library/Application Support/SensoClient/SensoClient.app`; this review did not confirm a stable macOS process name.

## Operating system support

- **Windows:** Senso 2.0 desktop client; 1.0 deployments may retain older filenames. ([source](https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration), First party).
- **macOS:** Senso 2.0 macOS client deployed through management tools. ([source](https://support.senso.cloud/support/solutions/articles/79000139244-2-0-mac-client-deployment), First party).

## Network telemetry

The vendor allowlist names `*.senso.cloud`, SignalR and Azure Blob. All are broad service or shared infrastructure; use process-bound traffic and tenant enrollment, not standalone DNS, for attribution.

## Signing certificates

A current executable signer and leaf certificate were not established in the reviewed guides. The Renato legal operator is not proof of the signing subject; verify a locally installed version.

## Company and iconography

Senso says Renato Software Ltd. was incorporated in 2015 in the United Kingdom and launched the cloud platform in 2018. Its official site uses a colored Senso wordmark; school deployment may show a tray/menu-bar icon and branded portal.

## Analyst notes

Version matters. Correlate the correct Windows folder with the service and tenant, then review remote-control events and policy changes. A SignalR or Azure Blob request is common to many products and has no independent Senso attribution.

## TPRM intake considerations

Because the service handles student activity and possible screenshots, ask for data-minimization settings, legal basis, retention, guardian/student notice, regional hosting, administrator roles and MFA, session consent, support access logs, export/deletion and incident response commitments. Review macOS privacy entitlements and Windows 1.0 migration separately.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:44:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://senso.cloud/) (First party)
- [Product or indicator evidence](https://senso.cloud/our-story/) (First party)
- [Product or indicator evidence](https://senso.cloud/eula/) (First party)
- [Product or indicator evidence](https://senso.cloud/platform/cross-platform-coverage/) (First party)
- [Product or indicator evidence](https://support.senso.cloud/support/solutions/articles/79000139198-2-0-anti-virus-configuration) (First party)
- [Product or indicator evidence](https://support.senso.cloud/support/solutions/articles/79000139244-2-0-mac-client-deployment) (First party)
- [Product or indicator evidence](https://support.senso.cloud/support/solutions/articles/79000116285-antivirus-configuration) (First party)
- [LOLRMM Senso.cloud record](https://lolrmm.io/tools/sensocloud/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
