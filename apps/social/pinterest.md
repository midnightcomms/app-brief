---
title: Pinterest
slug: pinterest
category: social
presence_mode: web
summary: Visual discovery, saved collections, shopping, and advertising service accessed through pinterest.com.
vendor: Pinterest, Inc.
website: https://www.pinterest.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T13:00:09Z'
supported_os:
- name: Browser-based access
  scope: Pinterest's web service can be accessed in a browser; the separately ranked Windows Store web app and macOS Safari Save extension have distinct installation identities.
  source: https://newsroom.pinterest.com/company/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: www.pinterest.com
    role: Official service entry host; a hit is a web-access lead, not proof of the Windows Store app or Safari extension
    source: https://newsroom.pinterest.com/company/
    source_party: first-party
  certificates: []
recent_research: []
---

# Pinterest

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pinterest). No exact NVD CPE was verified for Pinterest's hosted service; third-party clients and Store wrappers are separate components.

## Application brief

[Pinterest describes](https://newsroom.pinterest.com/company/) a visual search, collection, and shopping platform. People search or browse ideas, save Pins to boards, follow creators, and click through to merchants or other sites. Business accounts can publish content, manage ad campaigns, catalogs, audiences, and analytics. This brief tracks browser access to the official service at `www.pinterest.com`; it does not assign browser executables to Pinterest.

The [Windows Store record 9PFHDSF91B9R](https://www.microsoft.com/en-us/p/pinterest/9pfhdsf91b9r) names Pinterest Inc. A [third-party review of its Store release](https://onmsft.com/news/windows-10-news-recap-new-pinterest-app-arrives-in-microsoft-store-intel-makes-it-easier-to-check-integrated-graphics-settings-with-new-app-and-more/) describes it as a web-app shell, and a [2024 encrypted-traffic study](https://www.vut.cz/www_base/vav_priloha.php?prilohaID=287484&vavID=193364) identifies Pinterest among Store apps implemented as PWAs. Neither establishes the current Store package's executable, folder, or signer. The Store chart identity should stay **In progress** until its installed package is observed. The official [Save to Pinterest Mac app](https://apps.apple.com/us/app/save-to-pinterest/id6473649042?mt=12) is a separate Safari extension, not this Windows Store shell.

## Endpoint footprint

A browser visit can produce DNS, proxy, URL, browser-history, and identity-provider events for `www.pinterest.com`. The shared browser image may also be used for unrelated sites. Do not treat `msedge.exe`, `chrome.exe`, Safari, or a PWA window title as a Pinterest-specific process. No package-scoped Windows path, macOS extension executable, or code-signing leaf has been verified for this web profile.

## Operating system support

The [official company page](https://newsroom.pinterest.com/company/) lists Pinterest's web service at `pinterest.com` and separate iOS/Android clients. Browser access depends on an available supported browser and service connectivity; it is not a native Windows, macOS, or Linux client assertion. The [Mac Safari Save extension](https://help.pinterest.com/en/article/save-pins-with-the-pinterest-browser-button) and [Windows Store shell](https://www.microsoft.com/en-us/p/pinterest/9pfhdsf91b9r) need their own endpoint package evidence.

## Network telemetry

`www.pinterest.com` is the exact official web entry host. It is not a complete service allowlist: image delivery, authentication, advertising, and outbound merchant visits may use other hosts. A DNS lookup can represent a public Pin preview or embedded content without account login. Correlate a hit with proxy URL, browser history, authenticated account records, and business-account logs. Do not infer installation of the Store PWA or Safari extension from this hostname.

## Signing certificates

This browser-access profile has no Pinterest-specific local binary to sign. The Store listing's publisher and Apple's Safari extension seller are identity metadata, not leaf certificate observations for a device. Verify the installed package or extension signature separately before using signer searches.

## Company and iconography

[Pinterest's investor relations FAQ](https://investor.pinterestinc.com/resources/) dates the company's founding to **October 2008** in the **United States**. Its [SEC filing](https://www.sec.gov/Archives/edgar/data/1506293/000150629323000023/pins-20221231.htm) says it was incorporated that month as Cold Brew Labs and took the Pinterest, Inc. name in April 2012. The [investor newsroom](https://investor.pinterestinc.com/news-and-events/press-releases/press-releases-details/2023/Pinterest-Investor-Day-to-Take-Place-September-19-2023/default.aspx) dates the public service launch to **2010**. The official site and Store listing show the current stylized **P** icon; the icon alone cannot establish whether a browser tab, official extension, or third-party lookalike is in use.

## Analyst notes

The [Pinterest account-safety guide](https://help.pinterest.com/en/article/protect-your-account) advises checking the actual `pinterest.com` host and enabling two-factor authentication. Review account sessions, shared boards, business roles, and linked advertising assets when an event merits investigation. A suspicious page or email using Pinterest branding should be analyzed as possible impersonation; it is not an indicator for the legitimate service.

## TPRM intake considerations

**Potential risk.** Personal accounts can expose user interests and browsing context. Business accounts may hold brand content, merchant catalogs, audience data, ad billing, and delegated agency access. Pinterest's [privacy policy](https://policy.pinterest.com/en/privacy-policy) describes regional controller and advertising-data arrangements. The optional Save extension can receive broad Safari website access when enabled, so its permissions need separate review.

**Questions and evidence to request.** Identify the approved use case and account owner; inventory business profiles, ad accounts, catalogs, connected websites, agencies, and integrations. Review MFA, recovery, role grants, billing authority, audience uploads, tag deployment, consent, retention, deletion/export, regional data handling, incident notice, and offboarding. The [Business Manager role guide](https://help.pinterest.com/en/business/article/business-manager-access-roles-and-permissions) lists granular permissions; request an access export for the actual tenant. If the Safari extension or Store app is deployed, collect its exact package ID, version, permissions, signature, and endpoint path before approving it.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware research story was verified as specifically about the official Pinterest web service or exact Windows Store package. General social-media phishing statistics and older alleged breach reports were not reassigned to this product.

## Sources

- [Pinterest company and product overview](https://newsroom.pinterest.com/company/) (First party)
- [Official Pinterest web service](https://www.pinterest.com/) (First party)
- [Pinterest privacy policy](https://policy.pinterest.com/en/privacy-policy) (First party)
- [Account protection guidance](https://help.pinterest.com/en/article/protect-your-account) (First party)
- [Business Manager access roles](https://help.pinterest.com/en/business/article/business-manager-access-roles-and-permissions) (First party)
- [Pinterest Save extension instructions](https://help.pinterest.com/en/article/save-pins-with-the-pinterest-browser-button) (First party; separate product)
- [Exact Windows Store identity](https://www.microsoft.com/en-us/p/pinterest/9pfhdsf91b9r) (Third party; platform metadata)
- [Store web-app shell description](https://onmsft.com/news/windows-10-news-recap-new-pinterest-app-arrives-in-microsoft-store-intel-makes-it-easier-to-check-integrated-graphics-settings-with-new-app-and-more/) (Third party)
- [Store PWA deployment study](https://www.vut.cz/www_base/vav_priloha.php?prilohaID=287484&vavID=193364) (Third party; study scope)
- [Pinterest company founding FAQ](https://investor.pinterestinc.com/resources/) (First party)
- [Pinterest SEC filing on incorporation and name change](https://www.sec.gov/Archives/edgar/data/1506293/000150629323000023/pins-20221231.htm) (First party filing)
- [Pinterest service launch date](https://investor.pinterestinc.com/news-and-events/press-releases/press-releases-details/2023/Pinterest-Investor-Day-to-Take-Place-September-19-2023/default.aspx) (First party)
