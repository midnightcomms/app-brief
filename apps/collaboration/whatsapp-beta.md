---
title: WhatsApp Beta
slug: whatsapp-beta
category: collaboration
summary: Preview-channel WhatsApp Desktop client for linked messaging, calls, and file exchange on Windows.
vendor: WhatsApp Inc.
website: https://www.whatsapp.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: The Microsoft Store Beta package is a Windows desktop preview channel; build and minimum OS requirements
    may change.
  source: https://www.microsoft.com/en-us/p/whatsapp-beta/9nbdxk71nk08
  source_party: third-party
indicators:
  binaries:
  - value: WhatsApp.exe
    role: Observed Beta package process; confirm package family because stable WhatsApp uses the same filename
    source: https://www.bleepingcomputer.com/forums/t/805161/persistent-pups-across-pcs/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\5319275A.51895FA4EA97F_
    role: Observed Beta AppX package directory prefix; version and architecture vary
    source: https://www.bleepingcomputer.com/forums/t/805161/persistent-pups-across-pcs/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# WhatsApp Beta

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WhatsApp+Beta). No exact NVD CPE was established for the Microsoft Store Beta package; stable desktop and mobile WhatsApp editions are not interchangeable.

## Application brief

[WhatsApp Beta](https://www.microsoft.com/en-us/p/whatsapp-beta/9nbdxk71nk08) is the preview-channel Windows client for account-linked WhatsApp messaging. It supports the same business-relevant communication pattern as the stable client: employees can exchange messages and attachments, join group conversations, and place calls from a linked desktop session. Preview delivery increases change frequency and may expose users to regressions before stable release. The Store ID `9NBDXK71NK08` is distinct from the stable desktop ID `9NKSQGP7F2NH`.

## Endpoint footprint

A [2025 endpoint inventory](https://www.bleepingcomputer.com/forums/t/805161/persistent-pups-across-pcs/) (Third party, user-submitted log) shows `WhatsApp.exe` under `C:\Program Files\WindowsApps\5319275A.51895FA4EA97F_2.2504.1.0_x64__cv1g1gvanyjgm`. A [Store package index](https://dbox.tools/store/products/?package_identity_name=5319275A.51895FA4EA97F) (Third party) independently maps that package identity to Beta Store ID `9NBDXK71NK08`. The card uses the version-independent `5319275A.51895FA4EA97F_` prefix. `WhatsApp.exe` by itself is shared with stable and legacy WhatsApp and does not identify the Beta package. The generated process, signing, and network-activity hunts require that Beta package prefix. Confirm the package family or full process path and installed version.

## Operating system support

The reviewed [Beta Store listing](https://www.microsoft.com/en-us/p/whatsapp-beta/9nbdxk71nk08) concerns Windows. WhatsApp also has stable Windows and macOS clients and mobile apps, but this preview package does not establish a Mac or Linux Beta executable. Consult the separate WhatsApp card for those channels.

## Network telemetry

The Beta client uses WhatsApp service connectivity, but the reviewed evidence did not establish a Beta-exclusive hostname. Investigate destinations initiated by a process in the Beta AppX package, then compare approved service traffic and account activity. `web.whatsapp.com` is a browser entry point and is not a Beta-package network signature.

## Signing certificates

No full certificate subject or fingerprint was verified for this Beta build. The AppX publisher identity is not proof of the signer of every executable. Collect `Get-AppxPackage` publisher and `Get-AuthenticodeSignature` details from the installed version before allowlisting.

## Company and iconography

[WhatsApp's company overview](https://www.whatsapp.com/about/) (First party) describes the messaging service and its founders; [audited historical statements](https://www.sec.gov/Archives/edgar/data/1326801/000132680114000047/exhibit991auditedwhatsappi.htm) (Third party host, company filing) place the original WhatsApp Inc. in California in 2009. The green speech-bubble handset mark is the service identity; the Beta label identifies a release channel, not a separate company. Check the current contracting entity in vendor terms.

## Analyst notes

Preview deployment should be explicitly approved. Investigate a hit using package family, process path, signature, version, and linked account. A Beta installation is evidence of preview-channel use, not evidence of malicious activity.

## TPRM intake considerations

**Potential risk.** Linked personal accounts and attachment exchange can move business content outside managed retention, legal hold, and DLP controls. Preview builds can change functionality and security posture ahead of stable release.

**Questions and evidence to request.** Identify the business owner and approved accounts; document data retention, attachment controls, and linked-device offboarding; require a supported update channel and change owner; record the exact package family, version, signer, and rollback method; and confirm which WhatsApp or Meta entity supplies the service.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month research item was verified as specific to the Beta package. General WhatsApp attachment campaigns describe message delivery or user execution and must not be treated as a compromise of this Store build.

## Sources

- [WhatsApp Beta Microsoft Store identity](https://www.microsoft.com/en-us/p/whatsapp-beta/9nbdxk71nk08) (Third party Store listing)
- [Beta package path and process in endpoint log](https://www.bleepingcomputer.com/forums/t/805161/persistent-pups-across-pcs/) (Third party)
- [Beta Store ID to package identity map](https://dbox.tools/store/products/?package_identity_name=5319275A.51895FA4EA97F) (Third party)
- [WhatsApp company overview](https://www.whatsapp.com/about/) (First party)
- [WhatsApp Inc. historical filing](https://www.sec.gov/Archives/edgar/data/1326801/000132680114000047/exhibit991auditedwhatsappi.htm) (Third party host)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WhatsApp+Beta) (Third party)
