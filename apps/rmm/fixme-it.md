---
title: FixMe.it
slug: fixme-it
vendor: Techinline Ltd.
website: https://www.techinline.com/
summary: Windows remote-support product with attended and unattended client, expert console and file transfer.
category: rmm
supported_os:
- name: Windows
  scope: Techinline FixMe.it remote client and optional unattended installation.
  source: https://www.techinline.com/How-It-Works
  source_party: first-party
indicators:
  binaries:
  - value: TiClientCore.exe
    role: FixMe.IT client core observed in installed unattended and remote desktop paths.
    source: https://processchecker.com/file/TiClientCore.exe.html
    source_party: third-party
  - value: TiClientCoreLauncher.exe
    role: Unattended client launcher in versioned inventory samples; context only.
    source: https://processchecker.com/file/TiClientCoreLauncher.exe.html
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Techinline\Remote Desktop\TiClientCore.exe
    role: Observed installed remote desktop core path.
    source: https://processchecker.com/file/TiClientCore.exe.html
    source_party: third-party
  - value: C:\Program Files (x86)\Techinline\Unattended Client\
    role: Variable ID/version subdirectories; context only.
    source: https://processchecker.com/file/TiClientCore.exe.html
    source_party: third-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# FixMe.it

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=fixme%20it). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

FixMe.it is Techinline’s remote support service. An end user can launch an attended session with a client ID; technicians can also install an unattended client for persistent access and file transfer. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

Independent file inventory samples show `TiClientCore.exe` at `C:\Program Files (x86)\Techinline\Remote Desktop\TiClientCore.exe` and under versioned `Unattended Client` directories; `TiClientCoreLauncher.exe` is also observed there. The vendor describes the unattended workflow, but the path observations are historical samples and should be compared with the deployed release.

## Operating system support

Windows: Techinline FixMe.it remote client and optional unattended installation.

## Network telemetry

Techinline operates its support and account infrastructure. Domain names such as `fixme.it` are public access and download context, not proof of the persistent agent channel; pair observed connections with service and process evidence.

## Signing certificates

The independent inventory labels sampled client cores `Techinline Ltd.` as company metadata, which is not an Authenticode validation. No reusable signer or leaf certificate was established from a signature-specific source.

## Company and iconography

Techinline reports a 2006 start and Toronto, Canada headquarters. The FixMe.it web property carries the product brand and remote-support graphics, while custom client branding can be supplied to customers.

## Analyst notes

Attended client execution can be legitimate support, whereas an unexpected unattended install creates enduring access. Check customer authorization, client ID/session timing, service path, account owner and file-transfer history.

## TPRM intake considerations

Request unattended access authorization and expiration, technician MFA, session consent and recording, file transfer policy, log retention, custom branding rules, data handling, incident notice and uninstall steps.

**Intake evidence requests**

- Which account or expert console owns the unattended FixMe.it client?
- Show a ticket-to-session consent trail and controls on unattended file transfer.
- Provide session log/recording retention, storage location and support access terms.
- How are versioned Unattended Client services removed and credentials invalidated?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [Techinline product workflow](https://www.techinline.com/How-It-Works) (First Party)
- [FixMe.IT security white paper](https://www.techinline.com/portals/0/whitepapers/FixMeIT%20Security%20White%20Paper.pdf) (First Party)
- [Independent process inventory](https://processchecker.com/file/TiClientCore.exe.html) (Third Party)
- [LOLRMM FixMe.it record](https://lolrmm.io/tools/fixmeit/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
