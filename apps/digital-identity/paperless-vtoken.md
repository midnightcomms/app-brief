---
title: paperLESS vTOKEN
slug: paperless-vtoken
category: digital-identity
summary: certSIGN virtual token client that connects a local signing workflow to a cloud-held qualified certificate.
vendor: certSIGN S.A.
website: https://help.certsign.ro/ro/article/instalare-aplicatie-paperless-vtoken-cvjyvx/
first_party_domains:
- certsign.ro
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Windows 10 and 11 vendor installer; observed executable inventory is from older MSI builds.
  source: https://help.certsign.ro/ro/article/instalare-aplicatie-paperless-vtoken-cvjyvx/
  source_party: first-party
- name: macOS
  scope: Mac App Store app ID 6667100978, macOS Catalina or later; executable and bundle path are not established.
  source: https://www.certsign.ro/ro/document/paperless-websign-guide/#page=48
  source_party: first-party
indicators:
  binaries:
  - value: plvt.exe
    role: Windows virtual-token client observed in certSIGN Paperless vToken MSI inventory
    source: https://www.advanceduninstaller.com/Paperless-vToken-x64--66b94e10a08245d5c16d5aad5d18e89b-application.htm
    source_party: third-party
  - value: ksp_config.exe
    role: Windows Key Storage Provider configuration executable observed in the same MSI inventory
    source: https://www.advanceduninstaller.com/Paperless-vToken-x64--66b94e10a08245d5c16d5aad5d18e89b-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\certSIGN\Paperless vToken\plvt.exe
    role: Observed default MSI path for older Windows builds; may differ by version and selected install directory
    source: https://www.advanceduninstaller.com/Paperless-vToken-x64--66b94e10a08245d5c16d5aad5d18e89b-application.htm
    source_party: third-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
recent_research: []
---

# paperLESS vTOKEN

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=paperLESS%20vTOKEN). The NVD CPE API returned zero candidates for "paperLESS vTOKEN" on 2026-12-10. The NVD CVE keyword search also returned zero results. certSIGN trust services are separate scope; this is not proof of no vulnerabilities.

## Application brief

[paperLESS vTOKEN](https://help.certsign.ro/ro/article/instalare-aplicatie-paperless-vtoken-cvjyvx/) is certSIGN's local virtual-token client for using a qualified digital certificate stored in its cloud service. It lets compatible desktop applications request certificate use for document signing and authentication. The vendor says a user must have a certSIGN cloud certificate and approves use through the paperLESS webSIGN workflow. The desktop client is therefore an endpoint component of a broader identity and remote-signature service, not itself the cloud private-key store. Its presence does not prove that a signature was made or approved.

## Operating system support

- **Windows:** certSIGN lists Windows 10 and 11 and provides a Windows installer called `vToken-Launcher.exe`. That filename is an **installer**, not the installed app process. [Vendor support](https://help.certsign.ro/ro/article/instalare-aplicatie-paperless-vtoken-cvjyvx/) (First party); [vendor guide](https://www.certsign.ro/ro/document/paperless-websign-guide/#page=48) (First party).
- **macOS:** certSIGN lists Catalina or later and links directly to [Mac App Store ID 6667100978](https://apps.apple.com/ro/app/paperless-vtoken/id6667100978). The Store app is the chart identity; no Mac executable or bundle path was verified. [Vendor guide](https://www.certsign.ro/ro/document/paperless-websign-guide/#page=48) (First party).

## Endpoint footprint

An [inventory of a certSIGN Windows MSI build](https://www.advanceduninstaller.com/Paperless-vToken-x64--66b94e10a08245d5c16d5aad5d18e89b-application.htm) lists `plvt.exe` and `ksp_config.exe` under `C:\Program Files\certSIGN\Paperless vToken\`. A [second build inventory](https://www.advanceduninstaller.com/Paperless-vToken-x64--8c3bd92e5e80ff30557441ef5cdf9470-application.htm) independently lists the same binaries and directory family. `plvt.exe` is the product-specific Windows process lead; `ksp_config.exe` is supporting configuration context and is excluded from generated searches. The fixed path is context only because these samples predate the current release and the install directory may be selected by the user. The Mac Store package must be sampled before its process or path can be added.

## Network telemetry

The vendor says local certificate use is authorized through [paperLESS webSIGN](https://help.certsign.ro/ro/article/instalare-aplicatie-paperless-vtoken-cvjyvx/). This establishes a cloud-service dependency, but no stable client-specific hostname or flow was verified for a network detection. A browser visit to webSIGN or general certSIGN DNS traffic does not establish that the local vTOKEN client is installed. Attribute any connection using process, destination ownership, session context, and the certificate workflow.

## Signing certificates

The Mac App Store names **certSIGN S.A.** as developer, and the Windows inventories name certSIGN as application publisher. Neither establishes the code-signing leaf subject or fingerprint of a current installed binary. certSIGN also issues digital identity certificates for customers; those document-signing certificates are **not** the client's code-signing certificate. Verify Authenticode or `codesign`, certificate chain, package identity, and version on a known-good deployment before a signer hunt.

## Company and iconography

[certSIGN's history](https://www.certsign.ro/en/about-us/our-story/) dates the company to **2006** in **Romania** and identifies its Bucharest headquarters. It provides trust services, remote signing, digital identity, and cryptographic products across multiple countries. The [Mac App Store listing](https://apps.apple.com/ro/app/paperless-vtoken/id6667100978) provides the current paperLESS vTOKEN icon and the exact publisher identity. Its branding is an orientation cue, not proof of a valid installed client or trustworthy signing session.

## Analyst notes

The Windows `plvt.exe` process is an older-build presence lead. Corroborate it with certSIGN installation metadata, actual path, signer, version, and cloud-certificate enrollment. The Mac chart record should remain **In progress** until a sourced executable or bundle path for App Store ID 6667100978 is available. Do not use the Windows launcher installer name as an ongoing runtime indicator or equate app presence with a successful qualified signature.

## TPRM intake considerations

**Potential risk.** This client participates in legally significant signing and authentication. A compromised endpoint, weak approval controls, or a service interruption could affect signature authorization, availability, and auditability. Cloud-held certificate keys, account recovery, authorization prompts, and relying-party validation need review alongside the desktop executable.

**Questions and evidence to request.** Confirm certificate and account ownership, permitted signing actions, identity proofing, MFA and approval method, private-key custody and HSM assurance, key revocation, audit logs, jurisdiction and data residency, incident notification, availability targets, client update channel, patch owner, code-signing details, and offboarding procedure. Determine which documents and metadata reach certSIGN services versus remaining local.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:09:07Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month report was verified as concerning exploitation or malware abuse of this exact vTOKEN desktop client. Reports about certSIGN services or other paperLESS components require separate scope review.

## Sources

- [Vendor installation and operating-system guidance](https://help.certsign.ro/ro/article/instalare-aplicatie-paperless-vtoken-cvjyvx/) (First party)
- [Vendor guide linking the exact Mac App Store ID and Windows installer](https://www.certsign.ro/ro/document/paperless-websign-guide/#page=48) (First party)
- [Mac App Store product and developer identity](https://apps.apple.com/ro/app/paperless-vtoken/id6667100978) (Third party)
- [Windows MSI executable and path inventory, build 1.0.7760](https://www.advanceduninstaller.com/Paperless-vToken-x64--66b94e10a08245d5c16d5aad5d18e89b-application.htm) (Third party)
- [Windows MSI executable and path inventory, build 1.0.8299](https://www.advanceduninstaller.com/Paperless-vToken-x64--8c3bd92e5e80ff30557441ef5cdf9470-application.htm) (Third party)
- [Company history and Romanian headquarters](https://www.certsign.ro/en/about-us/our-story/) (First party)
- [NVD CPE search endpoint](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=paperLESS%20vTOKEN) (Third party; zero candidates at review)
