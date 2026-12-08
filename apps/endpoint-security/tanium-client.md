---
title: Tanium Client
slug: tanium-client
category: endpoint-security
summary: Endpoint management client for inventory, patching, investigations, and response modules.
vendor: Tanium
website: https://www.tanium.com/platform/
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:02Z'
supported_os:
- name: Windows
  scope: Endpoint client; feature and version support follow the linked vendor requirements.
  source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
- name: macOS
  scope: Endpoint client on vendor-listed macOS versions; universal and older x86-64 client builds have different
    extension layouts.
  source: https://help.tanium.com/bundle/ug_platform_management_cloud/page/platform_management/client_configuration/requirements.html
  source_party: first-party
- name: Linux
  scope: System-level Tanium Client on vendor-listed Linux distributions; the default installation root is /opt/Tanium/TaniumClient,
    with version and module limits.
  source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
  source_party: first-party
- name: AIX
  scope: Endpoint client; feature and version support follow the linked vendor requirements.
  source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
- name: Solaris
  scope: Endpoint client; feature and version support follow the linked vendor requirements.
  source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
indicators:
  binaries:
  - value: TaniumClient.exe
    role: Windows application process
    source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
  - value: TaniumCX.exe
    role: Windows application process
    source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
  paths:
  - value: C:\Program Files (x86)\Tanium\Tanium Client\
    role: Documented Windows application directory
    source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: TaniumClient
      role: Native Tanium Client image listed in the first-party macOS process exclusion table
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
    - value: TaniumCX
      role: Client Extensions image; universal builds can run it from a nested app bundle
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
    - value: TaniumExecWrapper
      role: Optional standard-utilities helper on macOS; context only because it can be absent or short-lived
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Tanium/TaniumClient
      role: Default and Client Management fixed macOS installation directory; context only because folder presence
        does not prove agent execution
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/installation_path.html
      source_party: first-party
      detect: false
    - value: /Library/Tanium/TaniumClient/TaniumClient
      role: Native macOS Tanium Client executable in the vendor deployment guide
      source: https://help.tanium.com/bundle/ug_platform_management_cloud/page/platform_management/client_configuration/deploy_package_mac.html
      source_party: first-party
    - value: /Library/Tanium/TaniumClient/TaniumCX
      role: Client Extensions executable location in the vendor deployment guide
      source: https://help.tanium.com/bundle/ug_platform_management_cloud/page/platform_management/client_configuration/deploy_package_mac.html
      source_party: first-party
    - value: /Library/Tanium/TaniumClient/TaniumCX.app/Contents/MacOS/TaniumCX
      role: Client Extensions executable inside universal Tanium Client bundle; absent from older x86-64-only layout
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
    - value: /Library/Tanium/TaniumClient/Tools/StdUtils/TaniumExecWrapper
      role: Optional standard-utilities executable; context only
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/com.tanium.taniumclient.plist
      role: macOS launch daemon configuration file; context only
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/uninstalling.html
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: TaniumClient
      role: Native Tanium Client process listed by the publisher for Linux and Unix hosts; some builds use lowercase
        image spelling
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
      detect: true
    - value: TaniumCX
      role: Optional Tanium Client Extensions process on Linux when endpoint modules deploy it
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
      detect: true
    paths:
    - value: /opt/Tanium/TaniumClient
      role: Default Linux and Unix installation directory; existence alone is context, not proof of execution
      source: https://help.tanium.com/bundle/ug_client_cloud/page/_userguides_reuse/client/installation_path.html
      source_party: first-party
      detect: false
    - value: /opt/Tanium/TaniumClient/TaniumClient
      role: Default-root Tanium Client executable combined with publisher process-exclusion path
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
      detect: true
    - value: /opt/Tanium/TaniumClient/TaniumCX
      role: Default-root Client Extensions executable, present only where modules install it
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
      detect: true
recent_research:
- title: TAN-2026-086 - Tanium Client denial of service
  url: https://security.tanium.com/TAN-2026-086
  published_utc: '2026-11-03'
  scope_note: Publisher security bulletin for CVE-2026-108324; affects specified Tanium Client releases.
  source_party: first-party
- title: TAN-2026-116 - Tanium Client uncontrolled resource consumption
  url: https://security.tanium.com/TAN-2026-116/
  published_utc: '2026-11-18'
  scope_note: Publisher security bulletin for CVE-2026-108323; affects specified Tanium Client releases.
  source_party: first-party
---

# Tanium Client

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:tanium:tanium:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Tanium+Client). The NVD Tanium application family is broader than the endpoint Client. Only independently confirmed Tanium Client advisories are counted here; server, modules, and core content are excluded.

## Application brief

[Tanium Client](https://www.tanium.com/platform/) is the endpoint component of Tanium’s management platform. It exchanges targeted questions and results with the organization’s Tanium infrastructure and runs approved actions delivered through Tanium modules, including inventory, patching, investigations, and response. The Client is a separate installed component from Tanium Server and from optional Client Extensions; presence of one does not prove every Tanium module is deployed. The publisher lists Windows, macOS, Linux, AIX, and Solaris client hosts, with OS- and version-specific limits. [Requirements](https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html).

## Endpoint footprint

On Windows, Tanium lists `TaniumClient.exe` and optional `TaniumCX.exe` under the default `C:\Program Files (x86)\Tanium\Tanium Client\` directory on 64-bit systems. The 32-bit Windows default uses `C:\Program Files\Tanium\Tanium Client\`. [Install path](https://help.tanium.com/bundle/ug_client_cloud/page/_userguides_reuse/client/installation_path.html); [process exclusions](https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html).

On macOS, the default root is `/Library/Tanium/TaniumClient`. Native process images include `TaniumClient` (also documented as `taniumclient`), with `TaniumCX` where extensions are installed. Universal builds can place `TaniumCX` in `TaniumCX.app/Contents/MacOS/`; the optional `TaniumExecWrapper` path varies by module. The vendor documents `/Library/LaunchDaemons/com.tanium.taniumclient.plist` as a launch configuration artifact. [Deployment guide](https://help.tanium.com/bundle/ug_platform_management_cloud/page/platform_management/client_configuration/deploy_package_mac.html); [requirements](https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html).

On Linux, the default installation root is `/opt/Tanium/TaniumClient`. The publisher lists `TaniumClient` (or lowercase `taniumclient`) as the core process and `TaniumCX` when extensions are deployed; the corresponding default-root executables are `/opt/Tanium/TaniumClient/TaniumClient` and `/opt/Tanium/TaniumClient/TaniumCX`. AIX and Solaris share the `/opt/Tanium/TaniumClient` default root, but this catalog does not generate their process hunts. Custom install paths and module deployment change the footprint. [Install path](https://help.tanium.com/bundle/ug_client_cloud/page/_userguides_reuse/client/installation_path.html); [process exclusions](https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html).

## Network telemetry

Tanium Client talks to tenant-specific Tanium Server or Tanium Cloud destinations configured in its `ServerNameList`; the vendor’s CLI reference shows that setting using example tenant hostnames. There is no universal hostname that proves an endpoint is enrolled. Capture the actual server list, resolved IPs, proxy configuration, port policy, and adjacent client traffic for the deployment. The publisher also provides a cloud IP-range feed for firewall allowlists; it is a changing service inventory, not an application-presence indicator. [CLI reference](https://help.tanium.com/bundle/ug_client_cloud/page/client/cli_reference.html); [requirements](https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html).

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Tanium** brand. The [official product site](https://www.tanium.com/platform/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Operator permissions and action approval matter because the client supports broad fleet changes. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Device inventory, software state, query results, and action logs. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 2.** The publisher's linked advisories assign these CVE IDs in the 2026-06-08 through 2026-12-08 UTC publication window; checked 2026-12-08T22:18:00Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-108323](https://security.tanium.com/TAN-2026-116/) | 2026-11-18 | Uncontrolled resource consumption allows an unauthenticated adjacent-network attacker to crash Tanium Client. [Vendor confirmation](https://security.tanium.com/TAN-2026-116/) | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-108324](https://security.tanium.com/TAN-2026-086) | 2026-11-03 | An unauthenticated adjacent-network attacker could cause a denial of service in Tanium Client. [Vendor confirmation](https://security.tanium.com/TAN-2026-086) | 6.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [TAN-2026-086 - Tanium Client denial of service](https://security.tanium.com/TAN-2026-086) (3 November 2026, first party): CVE-2026-108324 affects specified Client 7.8.2 and 7.8.4 builds. The [CVE Program publication timestamp](https://app.opencve.io/cve/CVE-2026-108324) is 2026-11-03T22:14:49Z.
- [TAN-2026-116 - Tanium Client uncontrolled resource consumption](https://security.tanium.com/TAN-2026-116/) (18 November 2026, first party): CVE-2026-108323 affects specified Client 7.7.3, 7.8.2, and 7.8.4 builds. The [CVE Program publication timestamp](https://app.opencve.io/cve/CVE-2026-108323) is 2026-11-18T14:07Z.

Both bulletins describe adjacent-network, unauthenticated denial of service against the Client. They do not establish exploitation in the wild. Tanium Server, module, and Core Content advisories are outside this endpoint Client scope.

## Credits and sources

- [Tanium Client requirements](https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html) (First party)
- [Default installation directories](https://help.tanium.com/bundle/ug_client_cloud/page/_userguides_reuse/client/installation_path.html) (First party)
- [Tanium Client CLI reference](https://help.tanium.com/bundle/ug_client_cloud/page/client/cli_reference.html) (First party)
- [TAN-2026-086](https://security.tanium.com/TAN-2026-086) (First party)
- [TAN-2026-116](https://security.tanium.com/TAN-2026-116/) (First party)
- [CVE-2026-108324 publication record](https://app.opencve.io/cve/CVE-2026-108324) (Third party mirror of CVE Program data)
- [CVE-2026-108323 publication record](https://app.opencve.io/cve/CVE-2026-108323) (Third party mirror of CVE Program data)
