---
title: X-VPN
slug: x-vpn
category: vpn
summary: Consumer VPN client that creates an encrypted tunnel and offers region selection, DNS, and browsing controls.
vendor: LIGHTNINGLINK NETWORKS PTE. LTD.
website: https://xvpn.io/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:40:04Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9PKL3H9LWMB7 and vendor Windows installer; endpoint executable evidence is from the conventional installer, not an independently measured Store MSIX.
  source: https://xvpn.io/download/vpn-win
  source_party: first-party
- name: macOS
  scope: Separate vendor Mac client is advertised; no Mac process or path has been verified for this brief.
  source: https://xvpn.io/download/vpn-win
  source_party: first-party
- name: Linux
  scope: Separate vendor Linux client is advertised; no Linux process or path has been verified for this brief.
  source: https://xvpn.io/download/vpn-win
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: X-VPN.exe
    role: Windows installer client process observed in a 2024 sandbox run; verify version, path, publisher, and signature
    source: https://any.run/report/d3e35e6fc6fbffc97da93717590e25741237ca4a64574e3e02b6e1712e404918/7d332de1-143e-41d8-9bb2-cdd064829ef8
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\X-VPN\X-VPN.exe
    role: Observed conventional installer process path; Store MSIX path not measured
    source: https://any.run/report/d3e35e6fc6fbffc97da93717590e25741237ca4a64574e3e02b6e1712e404918/7d332de1-143e-41d8-9bb2-cdd064829ef8
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: Official Statement from X-VPN Regarding Credential Stuffing Risks
  url: https://xvpn.io/resources/statement-on-credential-stuffing-risks
  published_utc: '2026-12-10'
  scope_note: First-party account-security statement says suspected credential stuffing activity involved Windows and Android; vendor says it found no evidence of service or database compromise. It is not evidence of a compromised Windows binary.
chart_aliases:
- source_type: windows
  source_id: 9PKL3H9LWMB7
  name: 'X-VPN: Fast VPN & Secure Proxy'
  identity_source: https://www.microsoft.com/en-us/p/x-vpn-fast-vpn-secure-proxy/9pkl3h9lwmb7
  corroboration_source: https://xvpn.io/download/vpn-win
  scope_note: Vendor download page links the same X-VPN Microsoft Store item and Windows installer. The observed process/path is from the conventional Windows installer, not an independently measured Store MSIX. The Store publisher is the current Singapore operator; older Windows sample attribution names Free Connected. Validate exact installed distribution and signer before attribution.
---

# X-VPN

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=X-VPN). No exact NVD product CPE was found for the Windows X-VPN client. Platform-specific findings require affected-version and distribution review before attribution.

## Application brief

X-VPN provides a consumer VPN tunnel, region selection, private DNS, a kill switch, and optional browsing protection. Its [Windows download page](https://xvpn.io/download/vpn-win) (first party) offers a direct Windows installer and explicitly links the Microsoft Store distribution, item `9PKL3H9LWMB7`. It says Windows 10 and 11 are supported on x64 and ARM64. The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PKL3H9LWMB7?market=US&languages=en-US) (third party) records a `Windows.Desktop` package family `29645FreeConnectedLimited.X-VPN-FreeUnlimitedVPNPr_qjvpctbgym0d0`; the current chart listing names LIGHTNINGLINK NETWORKS PTE. LTD. as publisher. The old package-family namespace should not be treated as the current corporate operator or signer.

## Endpoint footprint

A [public 2024 sandbox run](https://any.run/report/d3e35e6fc6fbffc97da93717590e25741237ca4a64574e3e02b6e1712e404918/7d332de1-143e-41d8-9bb2-cdd064829ef8) (third party) of a vendor download observed `X-VPN.exe` at `C:\Program Files (x86)\X-VPN\X-VPN.exe`. A [Windows process inventory](https://www.file.net/process/x-vpn.exe.html) (third party) independently associates that name and directory with X-VPN and historical Free Connected attribution. The sandbox's automated verdict and the process site's risk score are not proof that all X-VPN builds are malicious. Their observations are version-specific, and neither source measures the current Store MSIX executable or path.

For presence hunting, require the name and conventional installer path together and validate file hash, product metadata, signature, installation channel, and package identity. A name-only hit can be spoofed. The chart link establishes product identity; it does not establish that this installer path occurs inside the Store package. No macOS or Linux executable/path was verified for generated searches.

## Operating system support

The [vendor download navigation](https://xvpn.io/download/vpn-win) lists Windows, macOS, and Linux desktop clients (first party). Windows is the chart-linked, endpoint-researched platform here. Separate Mac and Linux packages require their own process, path, and signer review before detection generation.

## Network telemetry

VPN endpoint IPs, ports, and protocols may change with region and configuration. `xvpn.io` is a vendor website and download domain, not a verified invariant client tunnel destination; it is deliberately excluded from generated domain detections. Investigate process-attributed outbound connections, network-adapter changes, DNS resolver changes, and traffic shifting into a VPN tunnel. A tunnel event alone does not prove access to any particular destination beyond the exit service.

## Signing certificates

A [third-party sample record](https://threatinfo.net/files/X-VPN.exe-bca6347d6f68e704f1fecd84f52d0852) identifies **Free Connected Limited** as the signer of one historical `X-VPN.exe` sample analyzed in 2024. That site also labels the sample Adware.Downloader; its verdict must not be generalized to other builds. The current Store publisher is LIGHTNINGLINK NETWORKS PTE. LTD., but no current installer or Store MSIX leaf signer, fingerprint, issuer, or validity dates were verified. Obtain a signed sample for each distribution before signer-based controls.

## Company and iconography

The [vendor history](https://xvpn.io/about-us) says X-VPN launched in **2017** and is based in **Singapore**. Its [press room](https://xvpn.io/press) says the current operator is **LIGHTNINGLINK NETWORKS PTE. LTD.** (first party), matching the chart's current Store publisher. Historical Windows package and sample metadata mention **Free Connected Limited**; vendor intake should request the entity transition, contractual counterparty, and signing history rather than equate these names. The vendor website and Store listing display the X-VPN wordmark and branded app icon.

## Analyst notes

An installed package, launched process, authenticated account, and active VPN tunnel are different observations. Record the distribution channel and version with any match. The conventional installer path is not an observed Store package path. The six-month account-security statement addresses credential stuffing risk, not a confirmed local binary compromise.

## TPRM intake considerations

**Potential risk.** A consumer VPN can route enterprise traffic outside approved DNS, web inspection, DLP, and geographic controls. The service operator may see connection metadata and control egress regions. Personal accounts and split-tunnel settings create policy and incident-response questions.

**Questions and evidence to request.** Request current legal operator and subcontractors, data-processing regions, independent no-logs and security audit scope, protocol and tunnel configuration, DNS and kill-switch behavior, managed policy controls, account protection and incident notification, retention, update channel, and signed Windows/macOS/Linux package inventory. Ask how the Free Connected historical publisher name maps to the current Singapore operator.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:40:04Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Official Statement from X-VPN Regarding Credential Stuffing Risks](https://xvpn.io/resources/statement-on-credential-stuffing-risks) (first party, 2026-12-10). The vendor reports suspected credential stuffing on Windows and Android accounts using credentials leaked elsewhere, and says it found no evidence that its services or databases were breached. Review user account exposure, password reuse, and protective controls; do not infer client malware from this report.

## Sources

- [Vendor Windows installer and Store options](https://xvpn.io/download/vpn-win) (First party; product features, platforms, and Store link; reviewed 2026-12-29 UTC)
- [Microsoft Windows package catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PKL3H9LWMB7?market=US&languages=en-US) (Third party; package identity and platform; reviewed 2026-12-29 UTC)
- [Public installer sandbox observation](https://any.run/report/d3e35e6fc6fbffc97da93717590e25741237ca4a64574e3e02b6e1712e404918/7d332de1-143e-41d8-9bb2-cdd064829ef8) (Third party; 2024 Windows process and path only; reviewed 2026-12-29 UTC)
- [Windows process inventory](https://www.file.net/process/x-vpn.exe.html) (Third party; historical process and vendor attribution; reviewed 2026-12-29 UTC)
- [Historical X-VPN.exe signer record](https://threatinfo.net/files/X-VPN.exe-bca6347d6f68e704f1fecd84f52d0852) (Third party; specific 2024 sample, not current Store signer; reviewed 2026-12-29 UTC)
- [Vendor company history](https://xvpn.io/about-us) (First party; 2017 launch and Singapore base; reviewed 2026-12-29 UTC)
- [Vendor press room](https://xvpn.io/press) (First party; current operator; reviewed 2026-12-29 UTC)
- [Vendor credential-stuffing statement](https://xvpn.io/resources/statement-on-credential-stuffing-risks) (First party; account-security scope; reviewed 2026-12-29 UTC)
- [NVD product-name search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=X-VPN) (Third party; CPE review; reviewed 2026-12-29 UTC)
