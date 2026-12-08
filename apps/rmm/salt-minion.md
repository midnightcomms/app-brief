---
title: Salt Minion
slug: salt-minion
vendor: Salt Project (Broadcom)
website: https://saltproject.io/
summary: Cross-platform Salt endpoint agent for remote execution, configuration enforcement, and software deployment.
category: rmm
supported_os:
- name: Windows
  scope: Managed salt-minion service; current EXE/MSI installers place binaries and configuration in separate Salt
    Project directories.
  source: https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/windows.html
  source_party: first-party
- name: macOS
  scope: Managed minion service installed from a PKG and controlled by the com.saltstack.salt.minion launchd label.
  source: https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/macos.html
  source_party: first-party
- name: Linux
  scope: Managed minion available as distribution-specific RPM/DEB or onedir package; systemd service and layout
    vary by package.
  source: https://docs.saltproject.io/salt/install-guide/en/latest/topics/salt-supported-operating-systems.html
  source_party: first-party
indicators:
  binaries:
  - value: salt-minion.exe
    role: Windows managed minion service executable observed in Broadcom troubleshooting case
    source: https://knowledge.broadcom.com/external/article/402726/saltminion-services-on-a-windows-machine.html
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\Salt Project\Salt\
    role: Current Windows EXE/MSI default binary directory for versions 3004 and later
    source: https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/windows.html
    source_party: first-party
    detect: true
  - value: C:\ProgramData\Salt Project\Salt\
    role: Windows configuration, logs, and cache directory; context only
    source: https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/windows.html
    source_party: first-party
    detect: false
  - value: C:\Salt\
    role: Historical pre-3004 Windows root; legacy context only
    source: https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/windows.html
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: Salt security advisory release - 2026-DEC-01
  url: https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/
  published_utc: '2026-12-01'
  scope_note: Publisher advisory; ten explicitly minion-impact CVEs are listed below, while master-only issues are
    excluded.
updated: '2026-12-08'
updated_utc: '2026-12-08T22:10:46Z'
platform_indicators:
  macOS:
    processes:
    - value: salt-minion
      role: Salt managed endpoint daemon name; corroborate launchd label
      source: https://docs.saltproject.io/en/3006/topics/development/architecture.html
      source_party: first-party
      detect: true
    paths:
    - value: /opt/salt/
      role: Mac native package program files in Salt project repository mirror; package-version scoped
      source: https://fossies.org/linux/salt/pkg/macos/README.md
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: salt-minion
      role: Linux managed endpoint daemon and systemd service
      source: https://docs.saltproject.io/salt/install-guide/en/latest/topics/overview.html
      source_party: first-party
      detect: true
    paths:
    - value: /opt/saltstack/salt
      role: Default Linux onedir installation root for Salt packages
      source: https://docs.saltproject.io/en/latest/ref/configuration/nonroot.html
      source_party: first-party
      detect: false
    - value: /etc/salt/minion
      role: Default minion configuration file; context only
      source: https://docs.saltproject.io/en/master/ref/configuration/minion.html
      source_party: first-party
      detect: false
    - value: /var/log/salt/minion
      role: Default Salt minion log path; context only
      source: https://docs.saltproject.io/en/master/ref/configuration/minion.html
      source_party: first-party
      detect: false
---

# Salt Minion

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:saltstack:salt:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SaltStack%20Salt). This NVD CPE covers the broader Salt platform, not only the installed minion. The CVE table below is a reviewed minion-impact subset of the publisher advisory, not an NVD CPE-wide count or a statement about master-only issues.

## Application brief

Salt Minion is the endpoint-side daemon in the Salt configuration and remote-execution architecture. A configured master publishes jobs; the minion executes permitted functions and states, reports results, and can install software or change system configuration. The same Salt software also includes a separate master, API, SSH, and runners. This brief scopes endpoint presence and CVEs to the minion; a master-only issue does not become a minion CVE merely because both ship in Salt. [Architecture](https://docs.saltproject.io/en/3006/topics/development/architecture.html).

## Endpoint footprint

The current Windows installer defaults to `C:\Program Files\Salt Project\Salt\` for binary files and `C:\ProgramData\Salt Project\Salt\` for configuration, logs, and cache; a Broadcom troubleshooting case runs `salt-minion.exe` directly from the binary folder. Older installations may still use `C:\Salt\`. On macOS the official installer uses the `com.saltstack.salt.minion` launchd service. A project repository mirror documents `/opt/salt/` for native package files, but the exact executable path for every current PKG build has not been established. On Linux the service is `salt-minion`, with a default onedir root of `/opt/saltstack/salt` and configuration `/etc/salt/minion`. Restrict Mac and Linux hunts to process plus deployment context because several packages can change filesystem layout.

## Operating system support

- **Windows:** Managed salt-minion service; current EXE/MSI installers place binaries and configuration in separate Salt Project directories. ([source](https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/windows.html); first-party).
- **macOS:** Managed minion service installed from a PKG and controlled by the com.saltstack.salt.minion launchd label. ([source](https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/macos.html); first-party).
- **Linux:** Managed minion available as distribution-specific RPM/DEB or onedir package; systemd service and layout vary by package. ([source](https://docs.saltproject.io/salt/install-guide/en/latest/topics/salt-supported-operating-systems.html); first-party).

## Network telemetry

The minion connects to its operator-configured Salt master, ordinarily TCP 4505 for published jobs and TCP 4506 for returns. The default master hostname `salt` is a configuration placeholder, not a vendor cloud indicator. Capture the actual master IP/FQDN, accepted minion key, and expected egress ports per tenant; investigate an unexpected master even when the process is legitimate. [Vendor architecture](https://docs.saltproject.io/en/3006/topics/development/architecture.html).

## Signing certificates

A stable, current Windows Authenticode signer or macOS Developer ID certificate for the specific Salt Minion packages was not verified. Package identity depends on the installer channel and release. Record the installed package hash, repository source, signature status, and release-specific certificate before using signer in a high-confidence hunt.

## Company and iconography

Thomas Hatch began the open-source Salt Project in February 2011 according to his [project history](https://saltproject.io/blog/salt-project-policy-changes/). The supporting SaltStack company was founded in 2012 in Utah, United States, according to a [third-party acquisition report](https://www.prnewswire.com/news-releases/mercato-partners-traverse-fund-portfolio-company-saltstack-acquired-by-vmware-301140275.html); VMware acquired it in 2020 and Broadcom now sponsors the open-source project according to the [project about page](https://docs.saltproject.io/en/latest/topics/about_salt_project.html). The product uses the Salt Project wordmark and geometric salt-crystal icon shown in its [branding guide](https://github.com/saltstack/salt-branding-guide); do not infer binary signer from the logo or corporate lineage.

## Analyst notes

These indicators are application-presence leads. Confirm complete executable path, installed version, source package, signer, management owner, and an approved support record before attributing authorized use. An indicator hit alone does not prove a successful remote session or malicious intent.

## TPRM intake considerations

Treat Salt as a privileged automation control plane. Identify the master and minion owners, supported release branch, minion-key acceptance policy, RBAC/eauth rules, pillar secret handling, state provenance, software repository trust, log retention, and emergency revocation. Review Windows LocalSystem and Unix root execution, especially where custom modules or states can run commands. The December 2026 advisory includes ten minion-impact issues in this card, including a Windows local privilege escalation and network-triggered risks; prioritize fixed 3006.31, 3007.18, or 3008.6 builds. Master/API risks from the same advisory require a separate platform intake.

**Intake evidence requests**

- Show the installer or package, exact version, publisher, signer, and update chain.
- Document remote-access consent, role permissions, MFA, and session audit retention.
- List endpoint data collected, transfer endpoints, residency, and deletion procedures.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 10.** The publisher's linked advisories assign these CVE IDs in the 2026-06-08 through 2026-12-08 UTC publication window; checked 2026-12-08T22:10:46Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-59384](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | Unsafe __context__ pickling during parallel states can execute attacker-controlled Python code. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 8.8 (v3.1, High) |
| [CVE-2026-59325](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | RPM package installs from sources skipped GPG signature checks despite skip_verify false. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 8.1 (v3.1, High) |
| [CVE-2026-47855](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | Unauthenticated local Windows event-bus injection can schedule commands as the minion service account. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 7.8 (v3.1, High) |
| [CVE-2026-47854](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | Symlink handling in ssh.set_auth_key can enable local privilege escalation on a managed minion. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 7.8 (v3.1, High) |
| [CVE-2026-47815](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | Unauthenticated SSDP discovery can let a local-network adversary impersonate a master and run commands. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 8.8 (v3.1, High) |
| [CVE-2026-47799](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | Unsafe path joining permits a malicious or compromised master to write outside a minion cache root. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 7.2 (v3.1, High) |
| [CVE-2026-47797](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | rpm_lowpkg.diff command argument injection can execute shell commands as the minion process. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 7.2 (v3.1, High) |
| [CVE-2026-47796](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | Unsanitized network module arguments can execute shell commands as the minion process. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 7.2 (v3.1, High) |
| [CVE-2026-41867](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | Path-boundary and virtualenv argument validation flaws allow Python execution as the minion process. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 8.8 (v3.1, High) |
| [CVE-2026-41866](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 2026-12-03 | Symlink traversal in archive.unzip can write or read outside extraction directory. [Vendor confirmation](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) | 8.8 (v3.1, High) |

## Threat intelligence and security research

[Salt security advisory release — 2026-DEC-01](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) details 22 Salt CVEs across master, API, and minion. The ten entries below are those for which the vendor explicitly states a minion impact. This is a security release report, not evidence that any particular tenant was compromised.

## Credits and sources

- [https://saltproject.io/](https://saltproject.io/) (First party)
- [https://docs.saltproject.io/en/3006/topics/development/architecture.html](https://docs.saltproject.io/en/3006/topics/development/architecture.html) (First party)
- [https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/windows.html](https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/windows.html) (First party)
- [https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/macos.html](https://docs.saltproject.io/salt/install-guide/en/latest/topics/install-by-operating-system/macos.html) (First party)
- [https://docs.saltproject.io/salt/install-guide/en/latest/topics/salt-supported-operating-systems.html](https://docs.saltproject.io/salt/install-guide/en/latest/topics/salt-supported-operating-systems.html) (First party)
- [https://docs.saltproject.io/en/latest/ref/configuration/nonroot.html](https://docs.saltproject.io/en/latest/ref/configuration/nonroot.html) (First party)
- [https://docs.saltproject.io/en/master/ref/configuration/minion.html](https://docs.saltproject.io/en/master/ref/configuration/minion.html) (First party)
- [https://knowledge.broadcom.com/external/article/402726/saltminion-services-on-a-windows-machine.html](https://knowledge.broadcom.com/external/article/402726/saltminion-services-on-a-windows-machine.html) (First party)
- [https://fossies.org/linux/salt/pkg/macos/README.md](https://fossies.org/linux/salt/pkg/macos/README.md) (Third party)
- [https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/](https://saltproject.io/blog/advisory-3006-31-3007-18-3008-6/) (First party)
- [https://saltproject.io/blog/salt-project-policy-changes/](https://saltproject.io/blog/salt-project-policy-changes/) (First party)
- [https://docs.saltproject.io/en/latest/topics/about_salt_project.html](https://docs.saltproject.io/en/latest/topics/about_salt_project.html) (First party)
- [https://www.prnewswire.com/news-releases/mercato-partners-traverse-fund-portfolio-company-saltstack-acquired-by-vmware-301140275.html](https://www.prnewswire.com/news-releases/mercato-partners-traverse-fund-portfolio-company-saltstack-acquired-by-vmware-301140275.html) (Third party)
- [https://github.com/saltstack/salt-branding-guide](https://github.com/saltstack/salt-branding-guide) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SaltStack%20Salt](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SaltStack%20Salt) (Third party)
