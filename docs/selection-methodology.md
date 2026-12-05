---
category: documentation
title: Application selection methodology
---

# Application selection methodology

The workplace endpoint cohort is an **editorial set of 50 widely used applications**, not a statistically ranked top 50. No single public dataset ranks installed software across browsers, office tools, remote access, development tools, and endpoint security with comparable worldwide market share. The five original RMM products came from [G2's RMM selection](https://learn.g2.com/best-rmm-software). The broader set uses public workplace adoption signals, including [Okta's Businesses at Work report](https://www.okta.com/reports/businesses-at-work-archive/businesses-at-work-2025/), alongside product relevance to endpoint investigations and the availability of sourceable Windows process evidence.

The separate **AI web cohort contains the 50 products listed in [a16z's October 2026 Top 50 Gen AI Consumer Web Products](https://a16z.com/100-gen-ai-apps-7/)**. That list ranks web products by monthly visits using Similarweb, rather than endpoint installs or workplace adoption. Its methodology includes products where generative AI is central to the experience. This catalog uses that published list as a bounded definition of “most popular” for the AI batch. It does not infer that a product is installed, approved, or used by an organization's employees.

The catalog covers browsers, collaboration, cloud storage, productivity, developer tools, remote access, RMM, endpoint security, and AI tools. Category describes the principal use case; some products span several categories. The set is not a recommendation, approval list, deny list, or estimate of prevalence in any particular organization.

Indicators are version and deployment dependent. An endpoint profile uses a documented process name as a starting point, and includes a path, network destination, or certificate only when its cited evidence supports it. The AI web profiles use the official web entry hostname. A DNS lookup or network event may be caused by a visit, preview, or embedded resource and does not establish a native client installation or an authenticated account session. Native desktop clients, browser extensions, mobile apps, API calls, and backend domains require separate evidence before attributing them. Investigators should corroborate hits using browser and proxy logs, identity records, deployment records, tenant details, paths, hashes, and signatures as applicable. The `updated_utc` field is the time the profile content was reviewed for this catalog, not the vendor's release date or the age of the cited material.
