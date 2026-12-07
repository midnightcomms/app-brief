---
title: Vicarius vRx
slug: vicarius-vrx
category: rmm
summary: Cross-platform vulnerability remediation agent with patching and remote scripting.
vendor: Vicarius
website: https://www.vicarius.io/
first_party_domains:
- vicarius.io
updated: '2026-12-07'
updated_utc: '2026-12-07T04:02:14Z'
supported_os:
- name: Windows
  scope: vRx agent; current Windows install inventory independently lists topiad.exe under the Topia folder.
  source: https://www.vicarius.io/
  source_party: first-party
- name: Linux
  scope: vRx agent; /usr/share/vicarius/topiad independently appears in Elastic rule exception data.
  source: https://www.vicarius.io/
  source_party: first-party
- name: macOS
  scope: Vendor supports a macOS agent, but a current exact executable path has not been independently corroborated beyond the LOLRMM
    lead.
  source: https://www.vicarius.io/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: topiad.exe
    role: Unified Windows vRx agent observed in current Topia install inventory
    source: https://www.advanceduninstaller.com/Topia-2cb98a75b43912316f321441eaf0ad0e-application.htm
    source_party: third-party
  - value: vrxc.exe
    role: Companion command-line binary observed in Topia 6.2.4 inventory; execution semantics require local review
    source: https://www.advanceduninstaller.com/Topia-2cb98a75b43912316f321441eaf0ad0e-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Vicarius\Topia\
    role: Observed Windows Topia installation root; custom installation path may differ
    source: https://www.advanceduninstaller.com/Topia-2cb98a75b43912316f321441eaf0ad0e-application.htm
    source_party: third-party
  domains:
  - value: '*.vicarius.cloud'
    role: Tenant-specific dashboard and API family; network context alone does not establish a local agent
    source: https://docs.axonius.com/docs/vicarius
    source_party: third-party
    detect: false
  - value: vicarius-installer.s3.amazonaws.com
    role: Installation bucket reported by LOLRMM; traffic alone does not prove vRx execution
    source: https://lolrmm.io/tools/vicarius-vrx/
    source_party: third-party
    detect: false
  certificates: []
recent_research:
- title: 'The Tale of Two INC Ransom Notes: A Ransomware Timeline'
  url: https://www.huntress.com/blog/two-inc-ransom-notes
  published_utc: '2026-09-21'
  scope_note: Huntress observed a renamed vRx executable at C:\Program Files\7-Zip\HealthUpdater.exe during an INC ransomware investigation.
    The article does not establish exploitation of vRx or make that renamed path a normal installation indicator.
platform_indicators:
  Linux:
    processes:
    - value: topiad
      role: Linux vRx agent under vendor folder
      source: https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/linux/discovery_pam_version_discovery
      source_party: third-party
    paths:
    - value: /usr/share/vicarius/topiad
      role: Exact Linux agent path appearing in Elastic process exception
      source: https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/linux/discovery_pam_version_discovery
      source_party: third-party
  macOS:
    processes:
    - value: topiad
      role: LOLRMM-reported privileged helper; exact current binary not independently corroborated
      source: https://lolrmm.io/tools/vicarius-vrx/
      source_party: third-party
      detect: false
    paths:
    - value: /Library/PrivilegedHelperTools/topiad
      role: LOLRMM-reported macOS helper path; verify before detection use
      source: https://lolrmm.io/tools/vicarius-vrx/
      source_party: third-party
      detect: false
---

# Vicarius vRx

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Vicarius+vRx). Live NVD CPE keyword search returned no exact application CPE. No product-specific CVEs can be attributed from a CPE match; continue vendor and advisory review.

## Application brief

Vicarius vRx assesses and remediates software vulnerabilities through patch deployment, patchless controls, asset inventory, and vScript automation. The vendor says its agents cover Windows, macOS, and Linux; script actions can run across managed assets. This is a management platform with endpoint agents, not a single-purpose scanner. [Vendor platform](https://www.vicarius.io/) (first party).

## Endpoint footprint

On Windows, a Topia 6.2.4 software inventory lists `topiad.exe` and `vrxc.exe` beneath `C:\Program Files\Vicarius\Topia\`; `topiad.exe` is the primary detected agent. LOLRMM also lists `Topia.config` and `Trace\TopiaTrace.log` there. On Linux, Elastic's maintained rule logic independently names `/usr/share/vicarius/topiad` as a known parent process. LOLRMM reports a macOS helper at `/Library/PrivilegedHelperTools/topiad` and LaunchDaemon `io.vicarius.Topia.plist`; those macOS artifacts remain context until independently verified. [Windows install inventory](https://www.advanceduninstaller.com/Topia-2cb98a75b43912316f321441eaf0ad0e-application.htm), [Elastic Linux rule](https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/linux/discovery_pam_version_discovery), and [LOLRMM lead](https://lolrmm.io/tools/vicarius-vrx/) (third party).

## Operating system support

The vendor advertises vRx remediation for Windows, macOS, and Linux. Independently supported process/path detections here cover Windows and Linux. macOS support is a product fact, while its exact executable needs a current vendor or endpoint sample before an automatic rule. [Vendor platform](https://www.vicarius.io/) (first party).

## Network telemetry

Tenants use a `*.vicarius.cloud` dashboard name, confirmed by Axonius integration documentation. LOLRMM lists installer and patch distribution S3 endpoints such as `vicarius-installer.s3.amazonaws.com`, with HTTPS 443. Tenant dashboards and cloud buckets serve different roles; neither is a standalone endpoint-install proof. Attribute flows to the guarded agent, tenant, deployment region, and package version. [Axonius integration](https://docs.axonius.com/docs/vicarius) and [LOLRMM lead](https://lolrmm.io/tools/vicarius-vrx/) (third party).

## Signing certificates

LOLRMM reports a point-in-time Windows signer name `VICARIUS LTD` and SHA-1 thumbprint `9DD3F6768EB763F7978E6CB44162D84DD68EF2D7` for a sampled file. The page does not establish a current leaf certificate SHA-256 fingerprint, chain, or all platform signatures. Verify the installed binary before signer-based policy. [LOLRMM signing observation](https://lolrmm.io/tools/vicarius-vrx/) (third party).

## Company and iconography

Vicarius says it was founded in 2016. An Israeli company registry listing corroborates Vicarius Ltd. registration in Israel; the vendor now lists New York as headquarters and offices across several countries. The product uses the Vicarius and vRx marks shown on the vendor website. Treat legal signer, billing entity, and original company location as distinct facts. [Vicarius company history](https://www.vicarius.io/about-us) (first party); [Israeli company record](https://www.kycisrael.com/companies/515458966/vicarius-ltd/) (third party).

## Analyst notes

Correlate `topiad.exe` with the Vicarius Topia path or Linux `topiad` with `/usr/share/vicarius/`. Huntress observed a renamed vRx binary in a 7-Zip folder during a ransomware case. That renamed file is incident-specific, and its name or path should not be generalized into a normal vRx indicator. Review scripted patch actions and management account logs separately from agent presence.

## TPRM intake considerations

**Potential risk.** vRx can push software, run scripts, and alter endpoint defenses and patch state. Compromise or misuse of a tenant could scale across the managed fleet. Its inventory and vulnerability data can reveal sensitive asset details.

**Questions and evidence to request.** Ask for tenant region and subprocessor list, agent privileges, script approval and audit logs, SSO/MFA/RBAC, patch rings and rollback, virtual-patch behavior, data retention, cross-tenant isolation, supply-chain signing, incident notice, and independent assurance reports.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:59:10Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [The Tale of Two INC Ransom Notes: A Ransomware Timeline](https://www.huntress.com/blog/two-inc-ransom-notes), published 2026-09-21 (third party). Huntress identified a renamed Vicarius vRx executable in an unusual 7-Zip folder during a ransomware investigation. The report does not claim that vRx was exploited or that the renamed path is normal.

## Sources

- [LOLRMM Vicarius vRx entry](https://lolrmm.io/tools/vicarius-vrx/) (Third party; research lead)
- [Vicarius platform](https://www.vicarius.io/) (First party)
- [Vicarius company history](https://www.vicarius.io/about-us) (First party)
- [Windows Topia install inventory](https://www.advanceduninstaller.com/Topia-2cb98a75b43912316f321441eaf0ad0e-application.htm) (Third party)
- [Elastic Linux rule](https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/linux/discovery_pam_version_discovery) (Third party)
- [Huntress incident research](https://www.huntress.com/blog/two-inc-ransom-notes) (Third party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Vicarius+vRx) (Third party; live API refresh pending)
