---
title: Fantastical - Calendar
slug: fantastical-calendar
category: productivity
summary: Flexibits calendar and scheduling client that combines multiple accounts, invitations, tasks, and meeting availability.
vendor: Flexibits Inc.
website: https://flexibits.com/fantastical
updated: '2026-12-29'
updated_utc: '2026-12-29T23:41:06Z'
supported_os:
- name: macOS
  scope: Mac App Store item 975937182; a historical main-image path is paired with current first-party bundle-helper documentation, so confirm the receipt and current image on managed Macs.
  source: https://apps.apple.com/us/app/fantastical-calendar/id975937182
  source_party: third-party
- name: Windows
  scope: Separate Windows client; its package image is not asserted by this Mac detector.
  source: https://flexibits.com/fantastical
  source_party: first-party
- name: iOS
  scope: Separate iPhone client under the Fantastical subscription.
  source: https://apps.apple.com/us/app/fantastical-calendar/id975937182
  source_party: third-party
- name: iPadOS
  scope: Separate iPad client under the Fantastical subscription.
  source: https://apps.apple.com/us/app/fantastical-calendar/id975937182
  source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: Fantastical
      role: Main Mac image in an older process snapshot; require the full bundle image path and confirm current App Store receipt.
      image_path_guard: /Applications/Fantastical.app/Contents/MacOS/Fantastical
      source: https://gist.github.com/tylerball/4158094
      source_party: third-party
    - value: FantasticalMCP
      role: Optional 4.1.17-plus MCP helper named by Flexibits; context only because it runs only when explicitly configured.
      source: https://flexibits.com/fantastical/help/fantastical-mcp-server-in-app
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Fantastical.app/Contents/MacOS/Fantastical
      role: Main bundle image in a historical Mac process sample; current installed path and receipt need confirmation.
      source: https://gist.github.com/tylerball/4158094
      source_party: third-party
      detect: false
    - value: /Applications/Fantastical.app/Contents/Helpers/FantasticalMCP.app/Contents/MacOS/FantasticalMCP
      role: Current first-party documented optional in-app MCP helper path; not a general presence selector.
      source: https://flexibits.com/fantastical/help/fantastical-mcp-server-in-app
      source_party: first-party
      detect: false
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research: []
---

# Fantastical - Calendar

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Fantastical). NVD's reviewed exact-name search returned no Fantastical application CPE; calendar providers and plug-ins are separate product scopes.

## Application brief

[Fantastical](https://flexibits.com/fantastical) combines calendars and tasks from connected accounts, natural-language event creation, meeting invitations, availability links, and multiple time zones. Its [Mac App Store item 975937182](https://apps.apple.com/us/app/fantastical-calendar/id975937182) is listed as **Fantastical - Calendar**. Calendar contents can include confidential meeting subjects, attendees, locations, links, and attachments. A running client indicates access capability, not that a specific calendar was viewed or changed.

## Operating system support

The [Mac App Store listing](https://apps.apple.com/us/app/fantastical-calendar/id975937182) describes Mac, iPhone, iPad, and Apple Watch editions. The [vendor product site](https://flexibits.com/fantastical) also offers Windows. Only the Mac App Store identity and a Mac endpoint footprint are linked to this chart card; other clients need their own package review.

## Endpoint footprint

A [historical Mac process snapshot](https://gist.github.com/tylerball/4158094) records `/Applications/Fantastical.app/Contents/MacOS/Fantastical`. More recently, [Flexibits' 4.1.17-plus MCP setup guide](https://flexibits.com/fantastical/help/fantastical-mcp-server-in-app) names a `FantasticalMCP` helper beneath the same `Fantastical.app` bundle. The generated hunt uses the older main image with an exact bundle-path guard; the optional MCP helper is shown for analyst context only. The old process sample does not include App Store item ID **975937182**, so confirm current bundle identifier, receipt, version, and code signature before assigning a hit to the ranked Store product.

## Network telemetry

The client can synchronize with connected calendar providers and Flexibits services. Destination hosts vary with the user's accounts and scheduling integrations, and no app-exclusive remote host was verified for a durable presence rule. Pair network observations with the guarded Mac process and account configuration; Google or Microsoft calendar traffic alone cannot identify Fantastical.

## Signing certificates

The App Store lists **Flexibits Inc.** as developer. A [third-party Mac app catalog](https://appcatalog.cloud/apps/fantastical) describes bundle identifier `com.flexibits.fantastical2.mac` and Apple team ID `85C27NK92C`, but this is not a sampled current leaf certificate. Obtain an installed Store receipt and `codesign` result before adding a signer equality condition.

## Company and iconography

Flexibits' [15-year anniversary account](https://flexibits.com/blog/2026/05/happy-15th-birthday-fantastical-and-flexibits/) dates the product and company to **2011**. Its [about page](https://flexibits.com/about) gives a **United States** mailing address in New York. The multi-color calendar mark on the [App Store listing](https://apps.apple.com/us/app/fantastical-calendar/id975937182) is useful visual context, but not an endpoint identity control.

## Analyst notes

The Mac app may be expected for staff using shared scheduling. Check the installed bundle and receipt, the connected calendar and task accounts, sharing links, permissions, and whether the optional MCP server is enabled. A path hit may also represent a vendor-direct Mac installation; channel attribution requires the receipt.

## TPRM intake considerations

**Potential risk.** Calendar access can reveal people, internal projects, travel, meeting links, and customer details. Shared availability links and integrations can expose timing or attendee information. The [vendor's MCP guide](https://flexibits.com/fantastical/help/fantastical-mcp-server-in-app) adds an optional local integration that can let an AI client read scheduling data or create events when configured.

**Questions and evidence to request.** Identify connected account scopes, OAuth grants, MFA, sharing and availability defaults, retention, subprocessors, region, deletion/export, audit records, incident notice, and offboarding. Determine whether MCP or other automation integrations are allowed, how they are authenticated, what calendar actions they can perform, and how prompts and tool results are handled by the consuming agent.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:28:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security story was verified as specifically assessing this Mac client. The recently documented MCP integration is a feature and intake consideration, not evidence of a vulnerability.

## Sources

- [Mac App Store item 975937182](https://apps.apple.com/us/app/fantastical-calendar/id975937182) (Third-party platform; exact Mac product, developer, capabilities, and icon; GET reviewed 2026-12-29 UTC)
- [Mac process snapshot](https://gist.github.com/tylerball/4158094) (Third party; historical full Fantastical main image; GET reviewed 2026-12-29 UTC)
- [Fantastical MCP setup guide](https://flexibits.com/fantastical/help/fantastical-mcp-server-in-app) (First party; current bundle helper path and feature scope; GET reviewed 2026-12-29 UTC)
- [Flexibits company history](https://flexibits.com/blog/2026/05/happy-15th-birthday-fantastical-and-flexibits/) (First party; 2011 product/company timeline; GET reviewed 2026-12-29 UTC)
- [Flexibits about page](https://flexibits.com/about) (First party; US business address; GET reviewed 2026-12-29 UTC)
- [Mac app catalog bundle identity](https://appcatalog.cloud/apps/fantastical) (Third party; Mac bundle ID/team ID observation, not a current leaf certificate; GET reviewed 2026-12-29 UTC)
