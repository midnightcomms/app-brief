---
title: Auvik Collector
slug: auvik
vendor: Auvik Networks Inc.
website: https://www.auvik.com/
summary: Network discovery and monitoring collector installed on a selected Windows or Linux infrastructure
  host.
category: rmm
supported_os:
- name: Windows
  scope: Windows service collector with AuvikAgent and AuvikWatchdog services.
  source: https://support.auvik.com/hc/en-us/articles/208219653-Installing-the-Windows-collector-using-the-command-line
  source_party: first-party
- name: Linux
  scope: Ubuntu collector and Linux-hosted Docker/virtual collector; host and container footprints
    differ.
  source: https://support.auvik.com/hc/en-us/articles/18616185672852-Docker-FAQ
  source_party: first-party
indicators:
  binaries:
  - value: AuvikAgentService.exe
    role: Installed Windows collector agent service executable.
    source: https://support.auvik.com/hc/en-us/articles/208219653-Installing-the-Windows-collector-using-the-command-line
    source_party: first-party
    detect: true
  - value: AuvikWatchdogService.exe
    role: Installed Windows collector watchdog service executable.
    source: https://support.auvik.com/hc/en-us/articles/208219653-Installing-the-Windows-collector-using-the-command-line
    source_party: first-party
    detect: true
  - value: AuvikService.exe
    role: Command-line installer/service management utility, not a persistent agent.
    source: https://support.auvik.com/hc/en-us/articles/208219653-Installing-the-Windows-collector-using-the-command-line
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Auvik\AuvikAgentService.exe
    role: Example installed Windows agent image path.
    source: https://support.auvik.com/hc/en-us/articles/208219653-Installing-the-Windows-collector-using-the-command-line
    source_party: first-party
    detect: true
  - value: C:\Program Files\Auvik\AuvikWatchdogService.exe
    role: Example installed Windows watchdog image path.
    source: https://support.auvik.com/hc/en-us/articles/208219653-Installing-the-Windows-collector-using-the-command-line
    source_party: first-party
    detect: true
  domains:
  - value: my.auvik.com
    role: Tenant-domain suffix; exact customer prefix varies and this parent domain is context only.
    source: https://support.auvik.com/hc/en-us/articles/208219653-Installing-the-Windows-collector-using-the-command-line
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Auvik%20Collector
  scope_note: The exact Auvik Collector search returned zero NVD CPE dictionary entries during this
    review; a reliable mapped-CPE count is therefore unavailable.
cve_snapshot:
  checked_utc: '2026-12-08T22:02:19Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
platform_indicators:
  Linux:
    processes:
    - value: agent
      role: Collector diagnostic executable within the Docker container; generic name is not sufficient
        for a host-wide detection.
      source: https://support.auvik.com/hc/en-us/articles/215149766-Diagnose-issues-using-discovery-scanning-with-the-Auvik-collector
      source_party: first-party
      detect: false
    paths:
    - value: /var/auvik/bin/agent
      role: Docker collector diagnostic binary inside container namespace.
      source: https://support.auvik.com/hc/en-us/articles/215149766-Diagnose-issues-using-discovery-scanning-with-the-Auvik-collector
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# Auvik Collector

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Auvik%20Collector). The exact Auvik Collector search returned zero NVD CPE dictionary entries during this review; a reliable mapped-CPE count is therefore unavailable.

## Application brief

Auvik places a collector inside a customer network to discover devices, poll network services and send observations to its cloud tenant. The collector is one infrastructure deployment, not proof that Auvik software runs on every network device it discovers. Windows service and Linux/Docker collector forms are separately documented.

## Endpoint footprint

The Windows guide shows `AuvikAgentService.exe` and `AuvikWatchdogService.exe` installed under `C:\Program Files\Auvik` and registered as `AuvikAgent` and `AuvikWatchdog`. `AuvikService.exe` is setup/management context only. For Linux/Docker, vendor diagnostic guidance invokes `/var/auvik/bin/agent` inside a container; this command is a diagnostic entry point and should not be treated as a universal host-side running process. No native macOS collector installation was verified.

## Operating system support

- **Windows:** Windows service collector with AuvikAgent and AuvikWatchdog services. ([source](https://support.auvik.com/hc/en-us/articles/208219653-Installing-the-Windows-collector-using-the-command-line); first-party).
- **Linux:** Ubuntu collector and Linux-hosted Docker/virtual collector; host and container footprints differ. ([source](https://support.auvik.com/hc/en-us/articles/18616185672852-Docker-FAQ); first-party).

## Network telemetry

The installer provisions to a tenant host such as `nanook.my.auvik.com`; substitute the organization’s actual prefix. Correlate collector service start, site enrollment, outbound TLS to the configured tenant and authorized SNMP/SSH/discovery activity on the local network. Traffic to Auvik’s public marketing site does not establish collector presence.

## Signing certificates

No current Windows leaf code-signing certificate or verified signer subject for the cited collector binaries was established. Verify Authenticode on the installed images before signer-based hunting.

## Company and iconography

[Auvik’s company history](https://www.auvik.com/about/) dates its founding to 2011 in Canada and names Alex Hoff, Marc Morin and David Yach as founders. Its published brand history mentions a polar bear mascot introduced in 2014; that visual belongs to the publisher, not an endpoint indicator.

## Analyst notes

Use full service image paths, service registrations and tenant configuration to distinguish an Auvik collector from a filename spoof. The two Windows images have corroborated first-party paths. Linux container image and host paths vary by deployment, so no host-wide Linux path rule is generated from the diagnostic shell alone.

## TPRM intake considerations

Request collector placement, least-privilege network credentials, discovery ranges, management protocols, cloud tenant and residency, support access, API-key lifecycle, proxy use, logging and retention, patching cadence, subprocessors and offboarding. Confirm whether the collector can reach sensitive management VLANs.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:02:19Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No Auvik Collector-specific security or malware research story published within this six-month window was verified in this pass.

## Sources and credits

- [Windows collector command-line installation](https://support.auvik.com/hc/en-us/articles/208219653-Installing-the-Windows-collector-using-the-command-line) (first-party)
- [Docker collector FAQ](https://support.auvik.com/hc/en-us/articles/18616185672852-Docker-FAQ) (first-party)
- [Collector diagnostic paths](https://support.auvik.com/hc/en-us/articles/215149766-Diagnose-issues-using-discovery-scanning-with-the-Auvik-collector) (first-party)
- [Company history](https://www.auvik.com/about/) (first-party)
- [LOLRMM Auvik record](https://lolrmm.io/tools/auvik/) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
