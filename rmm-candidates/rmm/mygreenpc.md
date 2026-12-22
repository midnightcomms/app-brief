---
title: MyGreenPC
slug: mygreenpc
category: rmm
status: in-progress
source_category: RMM
source_party: third-party
source: LOLRMM
source_names:
- MyGreenPC
source_urls:
- https://lolrmm.io/tools/mygreenpc/
source_record_count: 1
identity_evidence:
- url: https://www.megaleecher.net/Free-Windows-Remote-Desktop-Utility-With-Remote-Power-On-Feature.htm
  party: third-party
identity_reviewed_utc: '2026-12-08T22:07:37Z'
source_supported_os_claims: []
updated: '2026-12-22'
updated_utc: '2026-12-22T19:54:29Z'
---

# MyGreenPC

## Research status

MyGreenPC was a Windows remote-desktop service with separate host and client utilities, file and clipboard features, remote printing, and remote power control. Independent 2010 coverage confirms the product and Windows use, and a 2013 Websense worksheet classifies it as remote access. The source feed's executable and domain entries lack an independently verified versioned package or endpoint trace. This remains an in-progress research lead with no downloadable detection templates.

## Independent identity evidence

- [MyGreenPC product review](https://www.megaleecher.net/Free-Windows-Remote-Desktop-Utility-With-Remote-Power-On-Feature.htm) (Third party; 2010): describes Windows technology, host and installer-less client utilities, and remote power-on.
- [Websense protocol worksheet](https://www.websense.com/content/support/library/web/v78/transition_kit/protocol_filter_worksheet.pdf) (Third party; 2013): lists MyGreenPC under remote-access protocols.

## Product and endpoint research

| Scope | Finding | Evidence limit |
| --- | --- | --- |
| Windows host and client | A 2010 review depicts separate host and client utilities and says the client could be downloaded and run without installation. | No versioned binary, executable name, installed folder, or signer is documented in that review. |
| Source filename | LOLRMM lists `mygreenpc.exe`. | No independent package or runtime observation was found for this exact file; do not use it as an approved detection selector. |
| Source domain | LOLRMM lists `mygreenpc.com` and subdomains; 2010 coverage linked to that website. | Historical website use does not prove a present endpoint destination or current domain ownership. No port or protocol behavior was verified. |

## Publisher boundary

The 2010 coverage establishes the product brand but not a legal publisher, country of origin, or founding year. A later company filing with the same name is insufficient to link that entity to this earlier remote-access service. Keep the publisher fields unresolved pending product-scoped records.

## Source-listed operating systems

LOLRMM does not record an OS. The independent 2010 product review describes a Windows-based host. No macOS or Linux host package was verified.

## Next research steps

Find a trustworthy versioned host and client package or technical guide. Verify actual process names, install paths, signing identity, and service destinations on Windows; separately resolve the historical publisher. Then check six-month threat and CVE mapping and run all publication gates.

## Credits and sources

- [LOLRMM source record](https://lolrmm.io/tools/mygreenpc/) (Third party)
- [MyGreenPC 2010 product review](https://www.megaleecher.net/Free-Windows-Remote-Desktop-Utility-With-Remote-Power-On-Feature.htm) (Third party)
- [Websense remote-access classification](https://www.websense.com/content/support/library/web/v78/transition_kit/protocol_filter_worksheet.pdf) (Third party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
- [LOLRMM Apache-2.0 license](../../licenses/LOLRMM-LICENSE.txt) (Third party)

Research reviewed 2026-12-22 19:54 UTC.
