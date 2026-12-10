---
title: TradingView
slug: tradingview
category: finance
summary: Financial charting and market-analysis desktop client, with a Windows MSIX endpoint footprint scoped to the observed package family.
vendor: TradingView, Inc.
website: https://www.tradingview.com/desktop/
updated: '2026-12-10'
updated_utc: '2026-12-10T13:17:16Z'
supported_os:
- name: Windows
  scope: TradingView Desktop MSIX, including direct publisher downloads; the observed image and path identify TradingView.Desktop but are not yet tied to Store product 9NDJWKSTBT25.
  source: https://www.tradingview.com/support/solutions/43000635187-troubleshooting-installation-problems-on-windows/
  source_party: first-party
- name: macOS
  scope: TradingView Desktop supports macOS through a separate app package; this card has no verified Mac executable path.
  source: https://www.tradingview.com/support/solutions/43000671618-what-is-tradingview-desktop/
  source_party: first-party
- name: Linux
  scope: TradingView Desktop supports Linux through snap and deb packages; this card has no verified Linux process/path.
  source: https://www.tradingview.com/support/solutions/43000624193-system-requirements-for-tradingview-desktop-app/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: TradingView.exe
    role: Windows Desktop MSIX main image observed under TradingView.Desktop WindowsApps package; require package-prefix guard
    source: https://github.com/tradesdontlie/tradingview-mcp/issues/42
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\TradingView.Desktop_
    role: Version-independent prefix for TradingView Desktop MSIX, observed in separate Windows installed-client reports
    source: https://github.com/tradesdontlie/tradingview-mcp/issues/42
    source_party: third-party
  domains:
  - value: tradingview.com
    role: Publisher web platform, market charts, and account access; not unique to desktop installation
    detect: false
    source: https://www.tradingview.com/about/
    source_party: first-party
  certificates: []
recent_research:
- title: Malicious sites use JavaScript to build malware in browser memory
  url: https://www.bleepingcomputer.com/news/security/malicious-sites-use-javascript-to-build-malware-in-browser-memory/
  published_utc: '2026-07-25'
  scope_note: Malvertising used fake TradingView pages as lures; the report does not identify a compromised official TradingView desktop package.
---

# TradingView

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TradingView+Desktop). No exact CPE was verified for TradingView Desktop Windows MSIX or its Store product 9NDJWKSTBT25.

## Application brief

[TradingView Desktop](https://www.tradingview.com/desktop/) gives traders and analysts a dedicated client for interactive market charts, watchlists, alerts, ideas, and account-backed analysis. The [publisher describes](https://www.tradingview.com/support/solutions/43000671618-what-is-tradingview-desktop/) Windows, macOS, and Linux versions. Its [Windows installation guidance](https://www.tradingview.com/support/solutions/43000635187-troubleshooting-installation-problems-on-windows/) calls the package `TradingView.appinstaller`; the [ranked Microsoft Store record](https://www.microsoft.com/en-us/p/tradingview/9ndjwkstbt25) identifies Windows product **9NDJWKSTBT25** and publisher TradingView, Inc. The endpoint evidence below identifies a TradingView MSIX family but does not yet prove the Store ID to family mapping. The website is a separate access channel and does not itself prove client installation.

## Endpoint footprint

A [2026 third-party troubleshooting report](https://github.com/tradesdontlie/tradingview-mcp/issues/42) shows `C:\Program Files\WindowsApps\TradingView.Desktop_3.0.0.7652_x64__n534cwy3pjxzj\TradingView.exe` on Windows 10. A separate [installed-client report](https://github.com/tradesdontlie/tradingview-mcp/issues/14) records the same package prefix and `TradingView.exe` with a different family suffix. The publisher's [MSIX installation guidance](https://www.tradingview.com/support/solutions/43000635187-troubleshooting-installation-problems-on-windows/) supports the packaging channel. The generated selector pairs `TradingView.exe` with the `TradingView.Desktop_` prefix; verify the current package family, manifest, image path, and signature. A [direct-download report](https://github.com/tradesdontlie/tradingview-mcp/issues/496) shows this family can also originate from a non-Store MSIX, so it cannot complete the exact Store chart card without a Store ID to family mapping. macOS and Linux are supported but lack reviewed OS-specific process and path evidence here.

## Operating system support

TradingView [confirms desktop clients for Windows, macOS, and Linux](https://www.tradingview.com/support/solutions/43000671618-what-is-tradingview-desktop/). Linux distributions use [snap or deb packages](https://www.tradingview.com/support/solutions/43000624193-system-requirements-for-tradingview-desktop-app/). The Windows Store ID and WindowsApps prefix do not identify installations on Mac or Linux.

## Network telemetry

The desktop app accesses market data and account services, but `tradingview.com` is also the public browser platform and a widely visited site. The reviewed evidence does not establish a stable, client-only hostname or TLS fingerprint. A domain hit is context only; correlate it with the guarded image, account activity, and destination before attributing the app.

## Signing certificates

The [Store listing](https://www.microsoft.com/en-us/p/tradingview/9ndjwkstbt25) names **TradingView, Inc.** as publisher, but a current installed MSIX package certificate and leaf signer for `TradingView.exe` were not independently measured. Publisher display text is not a signer fingerprint. Inspect the package signature and executable chain before signer policy.

## Company and iconography

TradingView is a charting platform and social network according to its [company site](https://www.tradingview.com/about/). A [Kazakhstan Stock Exchange partner announcement](https://kase.kz/files/press/en/12_12_2016_site_KASE_TradingView_eng.pdf) states the company was founded in **2011** and based in the **United States** at the time of that 2016 document. That is third-party historical company evidence; verify the current contracting entity during intake. Official [product](https://www.tradingview.com/desktop/) and [Store](https://www.microsoft.com/en-us/p/tradingview/9ndjwkstbt25) pages provide iconography references. Fake pages can copy the brand, so logos alone do not establish software provenance.

## Analyst notes

TradingView is often used for legitimate market research. A process path under its MSIX package is a presence lead, not evidence of trading, account authorization, or compromise. Review the installed Store identity, package family, user, image signature, browser or extension context, and any unusual child process or download. [July 2026 reporting](https://www.bleepingcomputer.com/news/security/malicious-sites-use-javascript-to-build-malware-in-browser-memory/) describes fake TradingView webpages in a malvertising campaign; it does not implicate the official desktop binary.

## TPRM intake considerations

**Potential risk.** Watchlists, alerts, account credentials, broker connections, and published ideas may reveal trading strategies or financial activity. The desktop client consumes live web content and integrates with an account-backed platform; fake download pages and credential phishing are relevant brand risks.

**Questions and evidence to request.** Establish the contracting entity, subscription and data licenses, account ownership, SSO/MFA and broker integration, market-data provenance, data retention and sharing, endpoint update and signing controls, security contacts, breach notice terms, authorized trading use, and controls for installations from the Store versus direct download. Verify the exact MSIX identity on a managed endpoint.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:17:16Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Malicious sites use JavaScript to build malware in browser memory](https://www.bleepingcomputer.com/news/security/malicious-sites-use-javascript-to-build-malware-in-browser-memory/) (Third party, 2026-07-25). Fake TradingView pages were used as lures to assemble malware in the browser; this is brand impersonation, not evidence that the official client was compromised.

## Sources

- [TradingView Desktop product and downloads](https://www.tradingview.com/desktop/) (First party)
- [Publisher desktop OS support](https://www.tradingview.com/support/solutions/43000671618-what-is-tradingview-desktop/) (First party)
- [Publisher Windows package guidance](https://www.tradingview.com/support/solutions/43000635187-troubleshooting-installation-problems-on-windows/) (First party)
- [Publisher desktop system requirements](https://www.tradingview.com/support/solutions/43000624193-system-requirements-for-tradingview-desktop-app/) (First party)
- [Publisher company overview and iconography](https://www.tradingview.com/about/) (First party)
- [Store item 9NDJWKSTBT25](https://www.microsoft.com/en-us/p/tradingview/9ndjwkstbt25) (Third party; Store metadata)
- [Observed Windows MSIX image and path](https://github.com/tradesdontlie/tradingview-mcp/issues/42) (Third party)
- [Independent installed-client path](https://github.com/tradesdontlie/tradingview-mcp/issues/14) (Third party)
- [Kazakhstan Stock Exchange company history](https://kase.kz/files/press/en/12_12_2016_site_KASE_TradingView_eng.pdf) (Third party)
- [2026 fake TradingView malvertising report](https://www.bleepingcomputer.com/news/security/malicious-sites-use-javascript-to-build-malware-in-browser-memory/) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TradingView+Desktop) (Third party)
