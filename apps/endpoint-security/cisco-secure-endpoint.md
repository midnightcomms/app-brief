---
title: Cisco Secure Endpoint
slug: cisco-secure-endpoint
category: endpoint-security
summary: Cisco's managed endpoint protection and EDR connector for Windows, macOS, and Linux.
vendor: Cisco
website: https://www.cisco.com/site/us/en/products/security/endpoint-security/secure-endpoint/index.html
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:29Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Secure Endpoint Windows connector; the versioned AMP installation directory can be changed by the installer.
  source: https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf
  source_party: first-party
- name: macOS
  scope: Secure Endpoint Mac connector; the rebrand retained ampdaemon and the /opt/cisco/amp support directory.
  source: https://www.cisco.com/c/en/us/support/docs/security/secure-endpoint/217702-cisco-secure-endpoint-mac-connector-rebr.pdf
  source_party: first-party
- name: Linux
  scope: Secure Endpoint Linux connector; supported distribution and kernel versions must be checked against Cisco's compatibility policy.
  source: https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf
  source_party: first-party
indicators:
  binaries:
  - value: sfc.exe
    role: Windows connector service and CLI executable; pair with the Cisco AMP install path because Windows also has a system sfc.exe
    source: https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf
    source_party: first-party
  - value: iptray.exe
    role: Optional Windows tray interface in the connector's versioned folder; absence does not exclude the service
    source: https://docs.amp.cisco.com/SecureEndpointPCConsoleUserGuide.pdf
    source_party: first-party
    detect: false
  - value: updater.exe
    role: Connector updater in the versioned Windows folder; ancillary component
    source: https://docs.amp.cisco.com/SecureEndpointPCConsoleUserGuide.pdf
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Cisco\AMP\
    role: Default Windows connector root; sfc.exe resides in a version-numbered child directory
    source: https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf
    source_party: first-party
  domains:
  - value: cloud-ec-asn.amp.cisco.com
    role: North America public-cloud file disposition endpoint; regional and private-cloud deployments differ
    source: https://www.cisco.com/c/en/us/support/docs/security/sourcefire-amp-appliances/118121-technote-sourcefire-00.html
    source_party: first-party
  - value: mgmt.amp.cisco.com
    role: North America public-cloud management server; DNS alone does not prove connector installation
    source: https://www.cisco.com/c/en/us/support/docs/security/sourcefire-amp-appliances/118121-technote-sourcefire-00.html
    source_party: first-party
  - value: intake.amp.cisco.com
    role: North America public-cloud event intake server; regional and private-cloud tenants vary
    source: https://www.cisco.com/c/en/us/support/docs/security/sourcefire-amp-appliances/118121-technote-sourcefire-00.html
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ampdaemon
      role: Mac connector daemon name retained after the Secure Endpoint rebrand
      source: https://www.cisco.com/c/en/us/support/docs/security/secure-endpoint/217702-cisco-secure-endpoint-mac-connector-rebr.pdf
      source_party: first-party
    paths:
    - value: /opt/cisco/amp/
      role: Mac connector support directory retained after the rebrand; current daemon image path not established here
      source: https://www.cisco.com/c/en/us/support/docs/security/secure-endpoint/217702-cisco-secure-endpoint-mac-connector-rebr.pdf
      source_party: first-party
      detect: false
    - value: /Applications/Cisco Secure Endpoint/
      role: Renamed Mac application directory, not necessarily the daemon image path
      source: https://www.cisco.com/c/en/us/support/docs/security/secure-endpoint/217702-cisco-secure-endpoint-mac-connector-rebr.pdf
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: ampdaemon
      role: Linux connector daemon under the product's /opt/cisco/amp/bin directory
      source: https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf
      source_party: first-party
    - value: ampupdater
      role: Linux connector updater; ancillary process
      source: https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf
      source_party: first-party
      detect: false
    - value: ampscansvc
      role: Linux scan service; component availability depends on connector version and policy
      source: https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf
      source_party: first-party
      detect: false
    paths:
    - value: /opt/cisco/amp/bin/ampdaemon
      role: Vendor-documented Linux connector daemon image path
      source: https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf
      source_party: first-party
recent_research:
- title: 'ClamAV Vulnerabilities Affecting Cisco Products: July 2026'
  url: https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-clamav-88cFYyxR.html
  published_utc: '2026-07-01'
  scope_note: Cisco explicitly lists affected Secure Endpoint connectors and fixed releases for bundled ClamAV parser flaws; the Windows impact differs from Linux and Mac.
- title: 'ClamAV Vulnerabilities Affecting Cisco Products: August 2026'
  url: https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-clamav-WuuvVd26.html
  published_utc: '2026-08-07'
  scope_note: Cisco identifies affected Windows, Mac, and Linux Secure Endpoint connectors and fixed versions; it reports no known malicious use of these flaws.
---

# Cisco Secure Endpoint

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:cisco:secure_endpoint:*:*:*:*:*:windows:*:*`, `cpe:2.3:a:cisco:secure_endpoint:*:*:*:*:*:macos:*:*`, `cpe:2.3:a:cisco:secure_endpoint:*:*:*:*:*:linux:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cisco%20Secure%20Endpoint). NVD lists separate Windows, macOS, and Linux Secure Endpoint connector CPEs. The Secure Endpoint Private Cloud appliance and stand-alone ClamAV are excluded. The CVEs below are NVD-mapped Secure Endpoint CPE findings in the six-month publication window; they concern the bundled ClamAV engine.

## Application brief

[Cisco Secure Endpoint](https://www.cisco.com/site/us/en/products/security/endpoint-security/secure-endpoint/index.html), formerly AMP for Endpoints, installs a policy-managed connector that inspects file activity, performs reputation and malware analysis, and reports endpoint events to a public or private management service. The product combines preventive scanning with endpoint detection and investigation features. Cisco's [best-practices guide](https://www.cisco.com/c/en/us/products/collateral/security/fireamp-endpoints/secure-endpoint-og.html) distinguishes Windows-only script and behavioral engines from the ClamAV-based scanning used on macOS and Linux. The console and optional Secure Client modules are related products, not proof that this specific connector is installed.

## Operating system support

- **Windows:** The [connector guide](https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf) documents `sfc.exe` in a versioned folder under `C:\Program Files\Cisco\AMP\`. `iptray.exe` is a tray component, not the service. A custom installation location can invalidate the default path hunt.
- **macOS:** Cisco's [rebrand document](https://www.cisco.com/c/en/us/support/docs/security/secure-endpoint/217702-cisco-secure-endpoint-mac-connector-rebr.pdf) says the displayed application directory became `/Applications/Cisco Secure Endpoint/` while `ampdaemon` and `/opt/cisco/amp/` retained their names. Extension names and approval state depend on version and MDM configuration.
- **Linux:** The [connector guide](https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf) lists `/opt/cisco/amp/bin/ampdaemon`, the updater, and scan service. Verify the distribution, kernel, connector build, and whether the tenant uses the public or private cloud before generalizing telemetry.

## Endpoint footprint

The Windows `sfc.exe` name collides with Microsoft's System File Checker. This brief therefore generates a **path-guarded** process hunt requiring the Cisco AMP directory; a filename-only hit is insufficient. The default directory contains version-numbered children, so the guard covers that root rather than a fixed release number. For Linux, pair the daemon name with `/opt/cisco/amp/bin/ampdaemon`. The macOS daemon basename is vendor-confirmed, but the reviewed rebrand document does not pin its current inner executable path; the Mac bundle directories are context only. A process hit shows connector execution, not that a policy is healthy, enrolled, or reporting.

## Network telemetry

Cisco's [required-server list](https://www.cisco.com/c/en/us/support/docs/security/sourcefire-amp-appliances/118121-technote-sourcefire-00.html) names North America public-cloud disposition, management, and intake hosts over TCP 443, with separate Europe, Japan, and private-cloud endpoints. The listed hostnames are useful only when attributed to a verified connector process or host package; a DNS event may also come from a browser, console user, proxy, or another Cisco integration. Do not turn the document's changing IP addresses into static detections. Check the tenant region and current allowlist when investigating blocked traffic.

## Signing certificates

The reviewed Cisco installation and support documents identify the publisher but do not expose a current Windows Authenticode subject, serial, or certificate fingerprint for `sfc.exe`. No signer rule is asserted. On a deployed endpoint, inspect the installed binary's signature, certificate chain, hash, and package version; check the Mac code signature and Linux package signature separately.

## Company and iconography

[Cisco's company history](https://heritage.cisco.com/1984_founds/) places its founding in **1984 in the United States**. The current Secure Endpoint name and Cisco brand assets appear on the [product page](https://www.cisco.com/site/us/en/products/security/endpoint-security/secure-endpoint/index.html). The older AMP for Endpoints name remains in paths and documentation, so a legacy icon or directory name alone should not be treated as a different vendor. Validate the legal contracting entity and tenant region during intake.

## Analyst notes

Endpoint security connectors run with extensive local privileges and can quarantine or isolate hosts. Confirm policy ownership, onboarding time, installed version, management tenant, and allowed response operators before treating a hit as approved or suspicious. A stopped service, missing tray icon, or missing Mac extension approval can leave a package installed without effective protection. `sfc.exe` under `C:\Windows\System32\` is the Windows operating-system utility and must not be attributed to Cisco.

## TPRM intake considerations

**Potential risk.** The connector sees file hashes and process events, and optional investigation features may collect richer host telemetry or support remote response. Misconfigured isolation or quarantine can disrupt business systems. Public-cloud data flows, region selection, third-party scanning engines, and retention need product- and contract-specific review.

**Questions and evidence to request.** Confirm the subscribed modules, supported OS and kernel matrix, management and response roles, MFA/SSO and audit-log coverage, isolation approval workflow, collection scope, data residency and retention, subprocessors, update and rollback controls, vulnerability disclosure and incident notification terms, and offboarding behavior. Request a sample installed binary inventory and signer baseline for each OS, plus evidence of policy health and uninstall protection. Distinguish the public-cloud service from Secure Endpoint Private Cloud and Secure Client integrations.

## CVEs published in the past six months

**NVD count for mapped CPE: 10.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-76414](https://nvd.nist.gov/vuln/detail/CVE-2026-76414) | 2026-11-18 | A vulnerability in Microsoft Compiled HTML Help (CHM) file scanning of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition on an affected device. This vulnerability is due to a logic error when scanning the CHM file and following the internal file pointers. An attacker could exploit this vulnerability by sending a crafted CHM… | 7.5 (v3.1, HIGH) |
| [CVE-2026-76411](https://nvd.nist.gov/vuln/detail/CVE-2026-76411) | 2026-11-18 | A vulnerability in the phishcheck functionality of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition on an affected device. This vulnerability is due to improper allocation of memory during processing of URLs. An attacker could exploit this vulnerability by sending a URL to be processed by the software. A successful exploit… | 7.5 (v3.1, HIGH) |
| [CVE-2026-20348](https://nvd.nist.gov/vuln/detail/CVE-2026-20348) | 2026-08-07 | A vulnerability in the XAR file format parser of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition or possibly other expanded impacts as a result of&nbsp;memory corruption on an affected device. This vulnerability is due to improper boundary checks for content in XAR files during scanning. An attacker could exploit this… | 7.5 (v3.1, HIGH) |
| [CVE-2026-20244](https://nvd.nist.gov/vuln/detail/CVE-2026-20244) | 2026-07-01 | A vulnerability in the DMG file format parser of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition, or possibly other expanded impacts, resulting from memory corruption on an affected device. This vulnerability is due to improper boundary checks for content in DMG files during scanning, which may result in an integer… | 7.5 (v3.1, HIGH) |
| [CVE-2026-20243](https://nvd.nist.gov/vuln/detail/CVE-2026-20243) | 2026-07-01 | A vulnerability in the ALZ file format parser of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition, or possibly other expanded impacts, resulting from memory corruption on an affected device. This vulnerability is due to improper boundary checks for content in ALZ files during scanning, which may result in an out-of-bounds… | 7.5 (v3.1, HIGH) |
| [CVE-2026-20217](https://nvd.nist.gov/vuln/detail/CVE-2026-20217) | 2026-07-01 | A vulnerability in the PESpin file format parser of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition, or possibly other expanded impacts, resulting from memory corruption on an affected device. This vulnerability is due to improper boundary checks for content in PESpin files during scanning, which may result in an… | 7.5 (v3.1, HIGH) |
| [CVE-2026-20216](https://nvd.nist.gov/vuln/detail/CVE-2026-20216) | 2026-07-01 | A vulnerability in the InstallShield file format parser of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition on an affected device. This vulnerability is due to improper handling of temporary resources during file scanning. An attacker could exploit this vulnerability by submitting a crafted InstallShield file to be scanned… | 7.5 (v3.1, HIGH) |
| [CVE-2026-20215](https://nvd.nist.gov/vuln/detail/CVE-2026-20215) | 2026-07-01 | A vulnerability in the 7z file format parser of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition, or possibly other expanded impacts, resulting from memory corruption on an affected device. This vulnerability is due to improper boundary checks for content in 7z files during scanning, which may result in an out-of-bounds… | 7.5 (v3.1, HIGH) |
| [CVE-2026-20214](https://nvd.nist.gov/vuln/detail/CVE-2026-20214) | 2026-07-01 | A vulnerability in the FSG file format parser of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition, or possibly other expanded impacts, resulting from memory corruption on an affected device. This vulnerability is due to improper boundary checks for content in FSG files during scanning, which may result in an out-of-bounds… | 7.5 (v3.1, HIGH) |
| [CVE-2026-20213](https://nvd.nist.gov/vuln/detail/CVE-2026-20213) | 2026-07-01 | A vulnerability in the PE file format parser of ClamAV could allow an unauthenticated, remote attacker to cause a DoS condition, or possibly other expanded impacts, resulting from memory corruption on an affected device. This vulnerability is due to improper boundary checks for content in PE files during scanning, which may result in an out-of-bounds… | 7.5 (v3.1, HIGH) |

## Threat intelligence and security research

Cisco's [July 2026 ClamAV advisory](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-clamav-88cFYyxR.html) and [August 2026 advisory](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-clamav-WuuvVd26.html) explicitly identify affected Secure Endpoint connectors and fixed release branches. NVD maps eight CVEs from the six-month publication window to the Secure Endpoint CPE family; vendor advisories describe additional bundled-engine issues that may not yet be mapped to that family. The August advisory says Cisco was not aware of malicious use at publication. Apply fixes by the installed connector version, not by assuming every current installation is vulnerable.

## Sources

- [Cisco Secure Endpoint product](https://www.cisco.com/site/us/en/products/security/endpoint-security/secure-endpoint/index.html) (First party; product and iconography)
- [Secure Endpoint user guide](https://docs.amp.cisco.com/en/SecureEndpoint/Secure%20Endpoint%20User%20Guide.pdf) (First party; Windows and Linux executables and locations)
- [Mac connector rebrand](https://www.cisco.com/c/en/us/support/docs/security/secure-endpoint/217702-cisco-secure-endpoint-mac-connector-rebr.pdf) (First party; macOS daemon and directories)
- [Required public-cloud servers](https://www.cisco.com/c/en/us/support/docs/security/sourcefire-amp-appliances/118121-technote-sourcefire-00.html) (First party; regional network scope)
- [Cisco founding history](https://heritage.cisco.com/1984_founds/) (First party; company origin)
- [NVD Secure Endpoint CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cisco%20Secure%20Endpoint) (Third party; CPE family)
- [Cisco July 2026 ClamAV advisory](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-clamav-88cFYyxR.html) (First party; affected connector versions and fixes)
- [Cisco August 2026 ClamAV advisory](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-clamav-WuuvVd26.html) (First party; affected connector versions and fixes)
