---
title: Cyberhaven Endpoint Agent
slug: cyberhaven-endpoint-agent
category: endpoint-security
summary: Cyberhaven Flow endpoint sensor for data lineage, DLP enforcement, and insider-risk telemetry.
vendor: Cyberhaven
website: https://www.cyberhaven.com/solutions/modernize-dlp
supported_os:
- name: Windows
  scope: Cyberhaven DLP endpoint sensor; specific package version varies.
  source: https://www.cyberhaven.com/solutions/modernize-dlp
  source_party: first-party
- name: macOS
  scope: Cyberhaven DLP endpoint sensor; exact local image path not public in reviewed material.
  source: https://www.cyberhaven.com/solutions/modernize-dlp
  source_party: first-party
- name: Linux
  scope: Cyberhaven DLP endpoint sensor; exact local image path not public in reviewed material.
  source: https://www.cyberhaven.com/solutions/modernize-dlp
  source_party: first-party
indicators:
  binaries:
  - value: Cyberhaven.exe
    role: Windows Cyberhaven sensor main executable
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: third-party
  - value: CyberhavenBackendConnector.exe
    role: Backend connector
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: third-party
    detect: false
  - value: CyberhavenFileOperationsEndpointSensor.exe
    role: File-operation sensor
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: third-party
    detect: false
  - value: CyberhavenHealthMonitor.exe
    role: Agent health monitor
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: third-party
    detect: false
  - value: CyberhavenSessionMonitor.exe
    role: Session monitor
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Cyberhaven\
    role: Windows Cyberhaven program folder; corroborated by one historical Lightbeam sample
    source: https://www.processchecker.com/file/Cyberhaven.exe.html
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators: {}
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T15:44:34Z'
---

# Cyberhaven Endpoint Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cyberhaven%20endpoint%20agent). No official NVD Cyberhaven endpoint-sensor CPE was established. A third-party synthetic CPE suggestion is not an NVD mapping and is excluded.

## Application brief

[Cyberhaven Flow](https://www.cyberhaven.com/solutions/modernize-dlp) uses an endpoint sensor to observe data movement and apply lineage-aware DLP policy across local applications, browsers, and transfer channels. The sensor is one component of a larger platform that also uses cloud connectors and browser extensions; browser-only presence must not be equated with installation of the endpoint sensor.

## Endpoint footprint

Cyberhaven [states](https://www.cyberhaven.com/solutions/modernize-dlp) that its endpoint agent supports Windows, macOS, and Linux. The best public Windows process list found is a [third-party product-specific exclusion in Fortra's Digital Guardian document](https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf): `cyberhaven.exe`, `cyberhavenbackendconnector.exe`, `cyberhavenfileoperationsendpointsensor.exe`, `cyberhavenhealthmonitor.exe`, and `cyberhavensessionmonitor.exe`. [One independent file observation](https://www.processchecker.com/file/Cyberhaven.exe.html) places `Cyberhaven.exe` version `1.0.21665.1817-gcad1` in `C:\Program Files\Cyberhaven\`. Only the main process plus guarded directory are active detectors; the other names are context because the exclusion document is from 2024 and the component set may have changed. Public product-specific executable names and paths for current macOS and Linux packages were not verified, so those operating systems have support entries but no emitted local detection indicators.

## Network telemetry

The [publisher's security policy](https://www.cyberhaven.com/legal/security-policy) describes TLS from endpoint sensors to a tenant-isolated backend on Google Cloud and says data is stored in North America by default, with other regions available on request. No universal Cyberhaven endpoint hostname was established. Validate the enrolled tenant URL, TLS certificate, process association, and local browser extension ID before attributing traffic; a shared GCP address is not evidence of the agent.

## Signing certificates

Cyberhaven [says](https://www.cyberhaven.com/legal/security-policy) endpoint sensor packages are code-signed for Windows and Apple platforms. A current signer common name, Apple Team ID, serial, and certificate fingerprint were not published in the reviewed sources. The company name in a file-version field is not a validated Authenticode subject. Do not use signer-only matching until an installed package is inspected.

## Company and iconography

An [EPFL annual report](https://www.epfl.ch/about/overview/wp-content/uploads/2018/11/EPFL-annual-report-2016.pdf) says Cyberhaven originated in early 2015 with EPFL researchers in Switzerland; later company sources place operations in California. The year and country refer to the project origin, not the current headquarters. Use the [Cyberhaven brand kit](https://www.cyberhaven.com/about/brand) for current marks; the endpoint sensor need not expose a distinct desktop icon.

## Analyst notes

The public Windows file sample and 2024 compatibility list are useful for hunting but do not prove every current package has the same layout. Treat macOS/Linux as documented support with an explicit process/path research gap. Keep the 2024 compromised Cyberhaven Chrome extension separate from the endpoint sensor; the [historical incident report](https://rhisac.org/threat-intelligence/cyberhaven-extension-compromise-part-of-broader-campaign-affecting-multiple-chrome-extensions/) is outside this brief's six-month research window but remains relevant to browser extension governance.

## TPRM intake considerations

**Potential risk.** Data-lineage telemetry and enforcement can reveal sensitive files, employee activity, and destination accounts. The required browser extension adds a separate update and supply-chain path, highlighted by the 2024 Chrome extension compromise.

**Questions and evidence to request.** Request current per-OS installer manifests, signer subjects and Team IDs, extension IDs and staged-update controls, exact sensor-to-tenant hostnames, data residency, source-file upload policy, retention, role access, subprocessors, incident response, independent test results, and offboarding deletion. Verify the Linux feature matrix rather than assuming Windows policy parity.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:44:34Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-scoped security or malware research was established in the six-month review window. Check current publisher advisories and independent reporting before relying on this list.
