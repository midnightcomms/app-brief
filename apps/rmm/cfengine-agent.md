---
title: CFEngine Agent
slug: cfengine-agent
vendor: Northern.tech
website: https://cfengine.com/
summary: Policy-driven infrastructure agent that enforces configuration, software, and compliance state on managed
  hosts.
category: rmm
supported_os:
- name: Windows
  scope: Enterprise client for the Windows Server versions in the publisher support matrix; Windows package layout
    differs from Linux.
  source: https://docs.cfengine.com/docs/master/release-notes/supported-platforms/
  source_party: first-party
- name: Linux
  scope: Community and Enterprise clients on supported distributions; policy hub and endpoint host are distinct
    roles.
  source: https://docs.cfengine.com/docs/master/release-notes/supported-platforms/
  source_party: first-party
indicators:
  binaries:
  - value: cf-agent.exe
    role: Windows CFEngine policy-execution binary; use the installed path to distinguish it from a copied tool
    source: https://cfengine.com/blog/2025/change-in-behavior-findfiles/
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\Cfengine\bin\cf-agent.exe
    role: Windows Enterprise cf-agent path shown in publisher documentation and Windows release examples
    source: https://cfengine.com/blog/2025/change-in-behavior-findfiles/
    source_party: first-party
    detect: true
  - value: C:\Program Files\Cfengine\
    role: Typical Windows CFEngine Enterprise work and install directory; localized Program Files path can differ
    source: https://docs.cfengine.com/docs/3.27/reference/special-variables/sys/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-08'
updated_utc: '2026-12-08T22:14:17Z'
platform_indicators:
  Linux:
    processes:
    - value: cf-agent
      role: Local policy execution engine
      source: https://docs.cfengine.com/docs/3.29/overview/directory-structure/
      source_party: first-party
      detect: true
    - value: cf-execd
      role: Scheduler daemon that launches cf-agent
      source: https://docs.cfengine.com/docs/3.29/overview/directory-structure/
      source_party: first-party
      detect: true
    - value: cf-serverd
      role: Optional client-side service for policy serving and Enterprise report collection; role-dependent
      source: https://docs.cfengine.com/docs/3.29/overview/directory-structure/
      source_party: first-party
      detect: false
    paths:
    - value: /var/cfengine/bin/cf-agent
      role: Packaged Linux policy-execution binary
      source: https://docs.cfengine.com/docs/3.29/overview/directory-structure/
      source_party: first-party
      detect: true
    - value: /var/cfengine/bin/cf-execd
      role: Packaged Linux scheduling daemon
      source: https://docs.cfengine.com/docs/3.29/overview/directory-structure/
      source_party: first-party
      detect: true
    - value: /var/cfengine/inputs/
      role: Locally cached policy on a managed host; context rather than binary proof
      source: https://docs.cfengine.com/docs/3.29/overview/directory-structure/
      source_party: first-party
      detect: false
    - value: /var/cfengine/ppkeys/
      role: Local host public/private key directory; context and sensitive material
      source: https://docs.cfengine.com/docs/3.29/overview/directory-structure/
      source_party: first-party
      detect: false
---

# CFEngine Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:northern.tech:cfengine:*:*:*:*:enterprise:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Northern.tech%20CFEngine). The verified CPE family is edition-scoped to CFEngine Enterprise and also covers the Linux policy hub and Mission Portal. It cannot establish a vulnerability count for a client alone or the Community edition. The CPE string is shown in an NVD affected-configuration record for CVE-2019-19394.

## Application brief

CFEngine is a configuration-management system that runs declarative policy on managed hosts. The `cf-execd` scheduler starts `cf-agent` to compare local state with policy and converge files, packages, services, and users; a policy hub distributes updates and Enterprise Mission Portal provides reporting. This card scopes endpoint presence to the managed client and distinguishes its host binaries from the hub and web UI. [Publisher component reference](https://docs.cfengine.com/docs/3.29/overview/directory-structure/).

## Endpoint footprint

On Windows Enterprise hosts, the publisher shows `C:\Program Files\Cfengine\bin\cf-agent.exe` and identifies `C:\Program Files\Cfengine` as the typical work directory. On packaged Linux hosts, `cf-agent` and `cf-execd` are under `/var/cfengine/bin/`; `/var/cfengine/inputs/` caches policy and `/var/cfengine/ppkeys/` holds trust keys. Some Linux hosts can also run `cf-serverd` for inbound policy/report operations, so that process alone does not distinguish a policy hub from a managed endpoint. Match the executable path, package, configuration, and enrollment state together. [Windows example](https://cfengine.com/blog/2025/change-in-behavior-findfiles/); [Linux layout](https://docs.cfengine.com/docs/3.29/overview/directory-structure/). The current publisher platform matrix lists Windows and Linux clients; macOS is not included as a supported packaged client, despite CFEngine being portable to some POSIX systems. [Platform matrix](https://docs.cfengine.com/docs/master/release-notes/supported-platforms/).

## Operating system support

- **Windows:** Enterprise client for the Windows Server versions in the publisher support matrix; Windows package layout differs from Linux. ([source](https://docs.cfengine.com/docs/master/release-notes/supported-platforms/); first-party).
- **Linux:** Community and Enterprise clients on supported distributions; policy hub and endpoint host are distinct roles. ([source](https://docs.cfengine.com/docs/master/release-notes/supported-platforms/); first-party).

## Network telemetry

The client connects to the organization-selected policy server on TCP 5308 to bootstrap and retrieve policy. The port can be overridden in policy-server configuration. Enterprise hubs may also connect inbound to client `cf-serverd` on TCP 5308 for report collection, so direction matters. No universal vendor SaaS destination identifies an enrolled client. Correlate the actual policy hub address, host keys, TLS settings, and successful policy transfer. [Publisher communication guide](https://docs.cfengine.com/docs/3.29/overview/client-server-communication/); [server port reference](https://docs.cfengine.com/docs/3.29/reference/components/cf-serverd/).

## Signing certificates

A stable Windows Authenticode signer or release-specific certificate for current CFEngine Enterprise MSI and binaries was not verified. The Northern.tech brand and MSI publisher are company identity clues, not proof of a verified signature. Collect the installed package hash, signing subject, certificate chain, and issuance time before using a signer condition.

## Company and iconography

The commercial CFEngine company now operates as Northern.tech, which says it was established in 2008 and develops CFEngine and Mender. [Company history](https://northern.tech/about-us). The company started in Oslo, Norway according to an independent [Scaleup Norway report](https://startupeuropepartnership.eu/wp-content/uploads/2016/10/SEPMonitor_Scaleup-Norway_DIGITAL.pdf#page=16), and the publisher described its Northern.tech rebrand in 2017. [Rebrand notice](https://northern.tech/careers/blog/welcome-to-northern-tech). The CFEngine software project itself began in 1993, before the company; the current publisher uses a CFEngine wordmark and geometric node icon on its [product site](https://cfengine.com/) and [slides](https://cfengine.com/slides/cfgmgmtcamp-2023-cfengine-on-odd-platforms.pdf#page=1).

## Analyst notes

These indicators are application-presence leads. Confirm complete executable path, installed version, source package, signer, management owner, and an approved support record before attributing authorized use. An indicator hit alone does not prove a successful remote session or malicious intent.

## TPRM intake considerations

Treat this as a privileged configuration-control system. Determine whether the host uses Community or Enterprise, who can edit and approve policy, where the policy hub lives, how host keys are accepted and rotated, and how command/file/package promises are reviewed. Verify outbound and any inbound TCP 5308 exposure, TLS configuration, hub backup and recovery, agent update cadence, change logs, and endpoint offboarding. Publisher-reported October 2026 PHP vulnerabilities concern the Enterprise hub package; they do not imply that the client contains PHP. [Scope statement](https://cfengine.com/blog/2026/php-cves-cve-2026-109618-and-cve-2026-109619/).

**Intake evidence requests**

- Show the installer or package, exact version, publisher, signer, and update chain.
- Document remote-access consent, role permissions, MFA, and session audit retention.
- List endpoint data collected, transfer endpoints, residency, and deletion procedures.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:14:17Z. The NVD CPE API was inaccessible during this review, and indexed six-month results do not establish a complete mapped-CPE count. The October 2026 PHP issues affect the Enterprise hub, not installed clients. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

The publisher discussed [PHP2Shell - Vulnerabilities in PHP (CVE-2026-109618 & CVE-2026-109619)](https://cfengine.com/blog/2026/php-cves-cve-2026-109618-and-cve-2026-109619/) on 22 October 2026. This is relevant to the CFEngine Enterprise control plane, but the vendor explicitly says the endpoint client is not directly affected. It is excluded from the client CVE count and from endpoint-only detection claims. No six-month client-specific malware or abuse report was verified.

## Credits and sources

- [https://cfengine.com/](https://cfengine.com/) (First party)
- [https://northern.tech/about-us](https://northern.tech/about-us) (First party)
- [https://docs.cfengine.com/docs/3.29/overview/directory-structure/](https://docs.cfengine.com/docs/3.29/overview/directory-structure/) (First party)
- [https://docs.cfengine.com/docs/master/release-notes/supported-platforms/](https://docs.cfengine.com/docs/master/release-notes/supported-platforms/) (First party)
- [https://cfengine.com/blog/2025/change-in-behavior-findfiles/](https://cfengine.com/blog/2025/change-in-behavior-findfiles/) (First party)
- [https://docs.cfengine.com/docs/3.29/overview/client-server-communication/](https://docs.cfengine.com/docs/3.29/overview/client-server-communication/) (First party)
- [https://docs.cfengine.com/docs/3.29/reference/components/cf-serverd/](https://docs.cfengine.com/docs/3.29/reference/components/cf-serverd/) (First party)
- [https://docs.cfengine.com/docs/3.27/reference/special-variables/sys/](https://docs.cfengine.com/docs/3.27/reference/special-variables/sys/) (First party)
- [https://cfengine.com/blog/2026/php-cves-cve-2026-109618-and-cve-2026-109619/](https://cfengine.com/blog/2026/php-cves-cve-2026-109618-and-cve-2026-109619/) (First party)
- [https://northern.tech/careers/blog/welcome-to-northern-tech](https://northern.tech/careers/blog/welcome-to-northern-tech) (First party)
- [https://cfengine.com/slides/cfgmgmtcamp-2023-cfengine-on-odd-platforms.pdf#page=1](https://cfengine.com/slides/cfgmgmtcamp-2023-cfengine-on-odd-platforms.pdf#page=1) (First party)
- [https://startupeuropepartnership.eu/wp-content/uploads/2016/10/SEPMonitor_Scaleup-Norway_DIGITAL.pdf#page=16](https://startupeuropepartnership.eu/wp-content/uploads/2016/10/SEPMonitor_Scaleup-Norway_DIGITAL.pdf#page=16) (Third party)
- [https://nvd.nist.gov/vuln/detail/cve-2019-19394](https://nvd.nist.gov/vuln/detail/cve-2019-19394) (Third party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Northern.tech%20CFEngine](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Northern.tech%20CFEngine) (Third party)
