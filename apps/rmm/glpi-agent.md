---
title: GLPI Agent
slug: glpi-agent
category: rmm
summary: Endpoint inventory and deployment agent that reports to a configured GLPI server and can
  run optional tasks.
vendor: GLPI project / Teclib
website: https://www.glpi-project.org/en/integration/glpi-agent/
supported_os:
- name: Windows
  scope: MSI package includes a Windows service and bundled Perl runtime.
  source: https://glpi-agent.readthedocs.io/en/latest/installation/index.html
  source_party: first-party
- name: Linux
  scope: Package and script installs include a glpi-agent systemd service.
  source: https://github.com/glpi-project/glpi-agent/blob/develop/contrib/unix/glpi-agent.service
  source_party: first-party
- name: macOS
  scope: Signed PKG and DMG agent packages are published; exact executable path is not established
    in this review.
  source: https://glpi-agent.readthedocs.io/en/latest/installation/index.html
  source_party: first-party
indicators:
  binaries:
  - value: wperl.exe
    role: Bundled Perl service runtime in observed Windows package; generic filename, context only
      until image path is verified.
    source: https://lolrmm.io/tools/glpi-agent/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\GLPI-Agent
    role: Documented default Windows install directory; not a full image path.
    source: https://glpi-agent.readthedocs.io/en/latest/installation/windows-command-line.html
    source_party: first-party
    detect: false
  - value: C:\Program Files\GLPI-Agent\perl\bin\wperl.exe
    role: Observed Windows service runtime image; third-party product record, validate local package
      version.
    source: https://lolrmm.io/tools/glpi-agent/
    source_party: third-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: false
platform_indicators:
  Linux:
    processes:
    - value: glpi-agent
      role: Official agent service executable.
      source: https://github.com/glpi-project/glpi-agent/blob/develop/contrib/unix/glpi-agent.service
      source_party: first-party
    paths:
    - value: /usr/bin/glpi-agent
      role: Official systemd service ExecStart path.
      source: https://github.com/glpi-project/glpi-agent/blob/develop/contrib/unix/glpi-agent.service
      source_party: first-party
recent_research:
- title: GLPI-Agent 1.18 has been released
  url: https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/
  published_utc: '2026-06-23'
  scope_note: Publisher advisory lists security fixes in the agent and optional modules.
- title: GLPI Agent 1.19 has been released.
  url: https://www.glpi-project.org/en/glpi-agent-1-19-has-been-released/
  published_utc: '2026-08-04'
  scope_note: Publisher advisory covers ToolBox and Deploy command execution fixes.
updated: '2026-12-07'
updated_utc: '2026-12-07T13:00:26Z'
---

# GLPI Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:glpi-project:glpi_agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GLPI+Agent). NVD Dictionary maps GLPI Agent as an application family. The product-specific vendor advisories below include optional agent plugins and tasks; check exposure and installed version.

## Application brief

[GLPI Agent](https://www.glpi-project.org/en/integration/glpi-agent/) is the endpoint component for GLPI inventory, deployment, network discovery and optional local web ToolBox functions. A [task reference](https://glpi-agent.readthedocs.io/en/latest/installation/index.html) distinguishes installation features and server-directed jobs. The agent can retrieve inventory or perform deployment actions according to configuration, so its effective risk depends on enabled plugins and task permissions. [LOLRMM](https://lolrmm.io/tools/glpi-agent/) tracks it as dual-use management software.

## Endpoint footprint

The [Windows MSI guide](https://glpi-agent.readthedocs.io/en/latest/installation/windows-command-line.html) documents `C:\Program Files\GLPI-Agent` as the default installation root. [LOLRMM](https://lolrmm.io/tools/glpi-agent/) observes a bundled `wperl.exe` service runtime under `perl\bin`, but this third-party sample path is context only because the reviewed first-party material did not fix a universal image path. On Linux, the [project systemd unit](https://github.com/glpi-project/glpi-agent/blob/develop/contrib/unix/glpi-agent.service) executes `/usr/bin/glpi-agent --daemon --no-fork`. macOS packages are documented, but no stable macOS process path or launch item was independently verified in this review; no macOS process hunt is generated.

## Operating system support

**Windows**, **Linux**, **macOS**. Deployment type and installer options may change paths.

## Network telemetry

The agent sends inventory and task results to an administrator-configured GLPI server, with optional local HTTP listener features. The [installation docs](https://glpi-agent.readthedocs.io/en/latest/installation/index.html) do not name a universal endpoint domain. `glpi-project.org` is a publisher site, not a reliable agent destination. Correlate connections with the local agent and server URL in approved configuration; review whether ToolBox/Proxy listeners are enabled.

## Signing certificates

The [project wiki](https://github.com/glpi-project/glpi-agent/wiki) states that macOS packages are signed and notarized and Windows MSI packaging is certified, but this review did not extract a reusable leaf certificate or verify a specific Windows signer. Record the actual signer and notarization identity from the installed package before using it in an allowlist.

## Company and iconography

GLPI is maintained by the GLPI project with commercial stewardship by Teclib. The [official project site](https://www.glpi-project.org/) provides product iconography and publisher context. The `glpi-agent` repository was created in 2019, which is a code-history date rather than Teclib incorporation; an exact founding country for the agent as a distinct product was not established.

## Analyst notes

The [1.18 security release](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) and [1.19 release](https://www.glpi-project.org/en/glpi-agent-1-19-has-been-released/) document agent-specific code execution and file-handling issues. Version, enabled plugin, listener exposure, and task type matter; a server-side GLPI or Inventory Plugin CVE should not be assigned to the agent. Confirm agent version on each OS and whether ToolBox, Proxy, Deploy, or database inventory are enabled.

## TPRM intake considerations

Ask which GLPI server receives inventory and credentials, how agent-to-server trust is established, what remote tasks are enabled, who can approve deployments, whether local ToolBox/Proxy listeners are exposed, how collected asset data is retained, and how agents are patched. Require evidence that versions incorporating the 1.18 and 1.19 security fixes have reached every platform.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 10.** The publisher's linked advisories assign these CVE IDs in the 2026-06-07 through 2026-12-07 UTC publication window; checked 2026-12-07T13:00:26Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-63444](https://www.glpi-project.org/en/glpi-agent-1-19-has-been-released/) | 2026-08-04 | Server-controlled Deploy archive filename may permit remote code execution. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-19-has-been-released/) | Not scored (Medium vendor rating) |
| [CVE-2026-63375](https://www.glpi-project.org/en/glpi-agent-1-19-has-been-released/) | 2026-08-04 | ToolBox base-folder configuration may permit remote code execution. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-19-has-been-released/) | Not scored (High vendor rating) |
| [CVE-2026-52768](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | 2026-06-23 | Deploy task archive extraction path traversal. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | Not scored (Medium vendor rating) |
| [CVE-2026-52765](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | 2026-06-23 | Oracle and DB2 inventory injection through server-supplied credentials. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | Not scored (Medium vendor rating) |
| [CVE-2026-52764](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | 2026-06-23 | MSSQL database inventory command injection. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | Not scored (High vendor rating) |
| [CVE-2026-49285](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | 2026-06-23 | Command injection in an unsecured ToolBox Results export path. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | Not scored (High vendor rating) |
| [CVE-2026-46615](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | 2026-06-23 | Database inventory command injection involving MySQL or PostgreSQL credential fields. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | Not scored (High vendor rating) |
| [CVE-2026-45621](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | 2026-06-23 | MongoDB inventory JavaScript injection. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | Not scored (High vendor rating) |
| [CVE-2026-42187](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | 2026-06-23 | Proxy plugin file injection when the uncommon local_store option is enabled. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | Not scored (Medium vendor rating) |
| [CVE-2026-40936](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | 2026-06-23 | ToolBox plugin path traversal may expose and remove files generated by the local service. [Vendor confirmation](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) | Not scored (High vendor rating) |

## Threat intelligence and security research

- [GLPI-Agent 1.18 has been released](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) — Publisher advisory lists security fixes in the agent and optional modules.
- [GLPI Agent 1.19 has been released.](https://www.glpi-project.org/en/glpi-agent-1-19-has-been-released/) — Publisher advisory covers ToolBox and Deploy command execution fixes.

## Credits and sources

- [https://glpi-agent.readthedocs.io/en/latest/installation/index.html](https://glpi-agent.readthedocs.io/en/latest/installation/index.html) (First party; installation and OS)
- [https://glpi-agent.readthedocs.io/en/latest/installation/windows-command-line.html](https://glpi-agent.readthedocs.io/en/latest/installation/windows-command-line.html) (First party; Windows root)
- [https://github.com/glpi-project/glpi-agent/blob/develop/contrib/unix/glpi-agent.service](https://github.com/glpi-project/glpi-agent/blob/develop/contrib/unix/glpi-agent.service) (First party; Linux service)
- [https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/](https://www.glpi-project.org/en/glpi-agent-1-18-has-been-released/) (First party; 1.18 security fixes)
- [https://www.glpi-project.org/en/glpi-agent-1-19-has-been-released/](https://www.glpi-project.org/en/glpi-agent-1-19-has-been-released/) (First party; 1.19 security fixes)
- [https://itcko.sk/en/glpi-agent-security-updates-1-18-and-1-19/](https://itcko.sk/en/glpi-agent-security-updates-1-18-and-1-19/) (Third party; independent security analysis)
- [https://lolrmm.io/tools/glpi-agent/](https://lolrmm.io/tools/glpi-agent/) (Third party; sample Windows runtime)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM project credit)
