---
title: Facebook
slug: facebook
category: social
summary: Meta social-network client and web service for feeds, groups, messages, Pages, and account activity.
vendor: Meta
website: https://www.facebook.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: The Microsoft Store listing is a Windows app; package process and path observations below are historical
    and require current-build confirmation.
  source: https://www.microsoft.com/en-us/p/facebook/9wzdncrfj2wl
  source_party: third-party
- name: macOS
  scope: Browser access to Facebook; no native Mac executable is claimed in this brief.
  source: https://www.facebook.com/
  source_party: first-party
- name: Linux
  scope: Browser access to Facebook; no native Linux executable is claimed in this brief.
  source: https://www.facebook.com/
  source_party: first-party
indicators:
  binaries:
  - value: Facebook.exe
    role: Historical Windows Store process in 2016 forensic study; context only
    source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4794233/
    source_party: third-party
    detect: false
  - value: WinUAPEntry.exe
    role: Observed UWP launcher in a Facebook.Facebook package; generic name requires package-path corroboration
    source: https://www.file.net/process/winuapentry.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Facebook.Facebook_
    role: Windows Store package directory prefix seen in forensic and process inventories
    source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4794233/
    source_party: third-party
  domains:
  - value: www.facebook.com
    role: Official Facebook web entry point; web traffic alone cannot establish Store-app installation
    source: https://www.facebook.com/
    source_party: first-party
  certificates: []
recent_research:
- title: 'SYS010 Reloaded: Malvertising Campaign Targeting Meta Business Accounts'
  url: https://www.bitdefender.com/en-us/blog/labs/sys010-reloaded-malvertising-campaign-targeting-meta-business-accounts
  published_utc: '2026-11-26'
  scope_note: Bitdefender describes malicious ads and extensions aimed at Facebook business accounts; it does
    not allege compromise of the official Facebook Store app.
---

# Facebook

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Facebook+Windows+Store). No exact NVD CPE was verified for the Facebook.Facebook Microsoft Store family; unrelated Facebook web/mobile issues are excluded.

## Application brief

[Facebook](https://www.facebook.com/) is Meta's social-network service for feeds, groups, Pages, messages, media, and business account administration. The [Windows Store listing](https://www.microsoft.com/en-us/p/facebook/9wzdncrfj2wl) identifies the chart app, but the reviewed executable evidence is from historical package versions. Business use can include Page ownership, advertising access, customer conversations, and account-linked authentication. A Store installation is not proof that any business account was accessed.

## Endpoint footprint

A [peer-reviewed Windows Store forensic study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4794233/) (Third party, 2016) observed `Facebook.exe` and package family `Facebook.Facebook_8xx8rvfyw5nnt`. A [process inventory](https://www.file.net/process/winuapentry.exe.html) (Third party) reports `WinUAPEntry.exe` under `C:\Program Files\WindowsApps\Facebook.Facebook_93.955.37739.0_x86__8xx8rvfyw5nnt`. `WinUAPEntry.exe` is a shared launcher name and the cited observation is version-specific; require the `Facebook.Facebook_` path or installed AppX package identity before attribution. The older `Facebook.exe` is listed for forensic context and excluded from generated process hunts. Generated Windows process and process-network hunts require the `Facebook.Facebook_` path; the separate DNS hunt remains a web-access lead.

On macOS and Linux, the reviewed access path is a browser session. No Mac or Linux Facebook-specific executable or installation path was verified; the Windows process and folder evidence must not be applied to those systems.

## Operating system support

This card's executable observations are Windows-specific. Facebook also works in a browser on macOS and Linux, but a browser session does not establish a native Facebook installation. Mobile app packages are outside this desktop footprint.

## Network telemetry

`www.facebook.com` is an official entry point and is suitable for web-access leads, but Facebook and Meta services use many changing hosts and shared infrastructure. Correlate network events with the `Facebook.Facebook_` package path, browser identity, account telemetry, and time. Domain contact alone does not prove Store-app use.

## Signing certificates

A product-specific code-signing subject or certificate fingerprint was not verified for the current Store build. The Store publisher display name and package family are identity context, not a substitute for Authenticode verification of an installed binary.

## Company and iconography

[Meta company history](https://about.meta.com/company-info/) (First party) describes the parent organization and its Facebook service; [third-party company history](https://en.wikipedia.org/wiki/Meta_Platforms) places founding in 2004 in the United States. The white “f” on a blue field remains recognizable Facebook iconography; obtain current brand assets from Meta rather than copying Store artwork. Page administration may involve a different legal and billing entity from a personal account.

## Analyst notes

The historical Store evidence is a presence lead, not proof of current packaging. Investigate AppX identity, version, file path, signer, and whether the user accessed a corporate Page or ad account. `WinUAPEntry.exe` can belong to other apps and should not be treated as a standalone Facebook signature.

## TPRM intake considerations

**Potential risk.** Corporate Pages and ad accounts can be targeted by credential phishing, malicious extensions, scam ads, and unauthorized administrators. Customer messages and uploaded media may contain personal data.

**Questions and evidence to request.** Identify Page and Business Manager owners, role grants, agency access, MFA and recovery controls; define retention and export for customer interactions; document payment methods and data regions; review ad-account abuse response; and obtain an inventory of approved browser extensions and any managed Store package deployments.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [SYS010 Reloaded: Malvertising Campaign Targeting Meta Business Accounts](https://www.bitdefender.com/en-us/blog/labs/sys010-reloaded-malvertising-campaign-targeting-meta-business-accounts) — 2026-11-26 UTC. Bitdefender reports malicious ads and extensions used to steal browser cookies and Meta Business data; the official Facebook client is not reported as compromised.

## Sources

- [Facebook Store listing](https://www.microsoft.com/en-us/p/facebook/9wzdncrfj2wl) (Third party)
- [Facebook and Skype Windows app forensic study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4794233/) (Third party)
- [WinUAPEntry.exe process inventory](https://www.file.net/process/winuapentry.exe.html) (Third party)
- [Meta company information](https://about.meta.com/company-info/) (First party)
- [Meta Business targeting report](https://www.bitdefender.com/en-us/blog/labs/sys010-reloaded-malvertising-campaign-targeting-meta-business-accounts) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Facebook+Windows+Store) (Third party)
