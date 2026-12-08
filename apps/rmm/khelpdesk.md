---
title: KHelpDesk
slug: khelpdesk
vendor: KHELPDESK TECHNOLOGY LTDA
website: https://khelpdesk.com/en-us/
summary: Brazilian remote support platform for unattended access, technician sessions, chat, file transfer, and
  device groups.
category: rmm
supported_os:
- name: Windows
  scope: Remote-support client on controlled and technician computers; vendor update notes describe Windows UI fixes.
  source: https://khelpdesk.com/en-us/
  source_party: first-party
- name: macOS
  scope: Vendor advertises a Mac app, but a product-scoped Mac executable and installation path remain unverified.
  source: https://khelpdesk.com/en-us/
  source_party: first-party
indicators:
  binaries:
  - value: KHelpDesk.exe
    role: Windows remote-support executable observed in LOLRMM and file metadata catalogs
    source: https://lolrmm.io/tools/khelpdesk/
    source_party: third-party
    detect: true
  paths: []
  domains:
  - value: painel.khelpdesk.com.br
    role: Account portal named in the vendor terms; portal visit alone is not agent evidence
    source: https://khelpdesk.com/pt-br/termos-de-uso/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
updated: '2026-12-08'
updated_utc: '2026-12-08T22:01:14Z'
---

# KHelpDesk

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KHelpDesk). No exact NVD CPE for the KHelpDesk remote-support client was established; similarly named help-desk systems are excluded.

## Application brief

KHelpDesk supplies remote access for support teams, including managed devices, technician permissions, chat, audio, and in-session file transfer. The vendor advertises white-label customer builds and access reports; a branded build may not preserve the standard Windows filename. Its product site lists Windows and Mac apps, while its update history describes both connection initiator and recipient sides. [Product](https://khelpdesk.com/en-us/) and [release notes](https://khelpdesk.com/en-us/update-history/).

## Endpoint footprint

LOLRMM identifies `KHelpDesk.exe`, and independent Windows file metadata catalog entries attribute this name to KHelpDesk/Kadoshi Sistemas. No trustworthy default Windows install directory was confirmed. The vendor offers a macOS application, but the exact Mac process and bundle path are not yet sourced. White-label variants require version, signer, and installed package checks instead of filename-only assumptions.

## Operating system support

- **Windows:** Remote-support client on controlled and technician computers; vendor update notes describe Windows UI fixes. ([source](https://khelpdesk.com/en-us/); first-party).
- **macOS:** Vendor advertises a Mac app, but a product-scoped Mac executable and installation path remain unverified. ([source](https://khelpdesk.com/en-us/); first-party).

## Network telemetry

The vendor terms identify `painel.khelpdesk.com.br` as an account portal and allow customized client portals. This is context-only; it is not a confirmed universal client relay hostname. The vendor describes remote access through NAT/firewalls but does not publish a stable, product-specific endpoint list in the reviewed sources. Correlate actual DNS and connection events with the agent process and customer tenant.

## Signing certificates

LOLRMM reports Windows sample signer names `KHELPDESK TECHNOLOGY LTDA` and `Maicon Luis Ferreira`. These are sample-scoped signer observations, not universal leaf certificate records or proof for a locally installed white-label build. Obtain Authenticode metadata for the exact binary before enforcement. [LOLRMM sample evidence](https://lolrmm.io/tools/khelpdesk/).

## Company and iconography

The [vendor terms](https://khelpdesk.com/pt-br/termos-de-uso/) name KHELPDESK TECHNOLOGY LTDA and a Brazilian company registration; a [Brazilian business-register mirror](https://casadosdados.com.br/solucao/cnpj/khelpdesk-technology-ltda-20370190000146) lists incorporation on 10 April 2014. The company site uses a KHelpDesk wordmark and supports customer-specific logos and colors through white-label packaging, so icon appearance alone is weak identity evidence.

## Analyst notes

These indicators are application-presence leads. Confirm complete executable path, installed version, source package, signer, management owner, and an approved support record before attributing authorized use. An indicator hit alone does not prove a successful remote session or malicious intent.

## TPRM intake considerations

Review technician MFA and access roles, unattended host enrollment, permission to transfer files or audio, session-report completeness, tenant separation, and white-label build identity. Request subprocessor and data-residency documentation, retention of connection logs, local user consent behavior, and certificate/version provenance for the exact package deployed.

**Intake evidence requests**

- Show the installer or package, exact version, publisher, signer, and update chain.
- Document remote-access consent, role permissions, MFA, and session audit retention.
- List endpoint data collected, transfer endpoints, residency, and deletion procedures.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:01:14Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or malware report published in the six months from 2026-06-08 through 2026-12-08 UTC was verified. Vendor update notes mention security updates but do not assign a CVE in the reviewed page; no CVE is inferred from that phrase.

## Credits and sources

- [https://khelpdesk.com/en-us/](https://khelpdesk.com/en-us/) (First party)
- [https://khelpdesk.com/en-us/update-history/](https://khelpdesk.com/en-us/update-history/) (First party)
- [https://khelpdesk.com/pt-br/termos-de-uso/](https://khelpdesk.com/pt-br/termos-de-uso/) (First party)
- [https://casadosdados.com.br/solucao/cnpj/khelpdesk-technology-ltda-20370190000146](https://casadosdados.com.br/solucao/cnpj/khelpdesk-technology-ltda-20370190000146) (Third party)
- [https://lolrmm.io/tools/khelpdesk/](https://lolrmm.io/tools/khelpdesk/) (Third party)
- [https://www.processchecker.com/file.php?%2F1106=&page=7431](https://www.processchecker.com/file.php?%2F1106=&page=7431) (Third party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KHelpDesk](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KHelpDesk) (Third party)
