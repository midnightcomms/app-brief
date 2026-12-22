---
title: HelpBeam
slug: helpbeam
category: rmm
status: in-progress
source_category: RMM
source_party: third-party
source: LOLRMM
source_names:
- HelpBeam
source_urls:
- https://lolrmm.io/tools/helpbeam/
source_record_count: 1
identity_evidence:
- url: https://web.archive.org/web/20141223111635/http://www.helpbeam.com/
  party: third-party
identity_reviewed_utc: '2026-12-08T22:07:11Z'
source_supported_os_claims: []
updated: '2026-12-22'
updated_utc: '2026-12-22T19:54:29Z'
---

# HelpBeam

## Research status

HelpBeam was a browser-started, attended remote-support service. A support representative and customer could join a session to view and control the customer's desktop and transfer files. Historical coverage documents a Windows Quick Connect installer, but its runtime filename, install path, signer, and service destinations remain unknown. The former domain is now offered for sale. This remains an in-progress research lead with no downloadable detection templates.

## Independent identity evidence

- [Archived HelpBeam website](https://web.archive.org/web/20141223111635/http://www.helpbeam.com/) (Third party; identity review recorded 2026-12-08)
- [HelpBeam 2008 product announcement](https://express-press-release.net/51/HelpBeam%20releases%20simple%20and%20affordable%20web-based%20remote%20%20support%20software.php) (HelpBeam-authored release on a third-party host): describes two-click attended support, keyboard and mouse control, and file transfer.
- [HelpBeam Quick Connect listing](https://www.handyarchive.com/Utilities/Network/90242-HelpBeam-Remote-Support-Quick-Connect.html) (Third party): identifies a Windows Quick Connect installer and legacy Windows versions.

## Product and endpoint research

| Scope | Finding | Evidence limit |
| --- | --- | --- |
| Windows installer | The third-party listing names `HelpBeamQuickConnectSetup.exe` for Quick Connect 1.0. | An installer filename is not the runtime process. No trusted package, hash, installed folder, or signer was verified. |
| Customer session | The HelpBeam-authored release says the customer could remove the application after the session. | No documented persistence or installation behavior can be inferred for every deployment. |
| Network | Historical material links to `helpbeam.com`. | The domain is [listed for sale](https://www.atom.com/name/HelpBeam); it must not be treated as a current HelpBeam service or a safe network detector. No product endpoint, port, or TLS identity was verified. |

## Publisher boundary

The 2008 release is attributed to **HelpBeam** as its author. A legal entity, founding year, and country of origin were not established from product-specific evidence. The domain sale further prevents assuming any present operator is the historical publisher.

## Source-listed operating systems

LOLRMM does not record an OS. The Quick Connect listing names Windows 2000, XP, Vista, and 7, plus Windows Server 2000 and 2003. Those are historical claims; no macOS or Linux host package was verified.

## Next research steps

Locate a trustworthy Quick Connect package or archived deployment guide and establish the runtime process, installation behavior, path, signer, and historical service endpoints. Verify the publisher's legal identity separately from the parked domain. Then review six-month threat and CVE mapping and run all publication gates.

## Credits and sources

- [LOLRMM source record](https://lolrmm.io/tools/helpbeam/) (Third party)
- [Archived HelpBeam website](https://web.archive.org/web/20141223111635/http://www.helpbeam.com/) (Third party)
- [HelpBeam-authored 2008 announcement](https://express-press-release.net/51/HelpBeam%20releases%20simple%20and%20affordable%20web-based%20remote%20%20support%20software.php) (First-party claim on third-party host)
- [Quick Connect installer listing](https://www.handyarchive.com/Utilities/Network/90242-HelpBeam-Remote-Support-Quick-Connect.html) (Third party)
- [Current HelpBeam domain sale listing](https://www.atom.com/name/HelpBeam) (Third party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
- [LOLRMM Apache-2.0 license](../../licenses/LOLRMM-LICENSE.txt) (Third party)

Research reviewed 2026-12-22 19:54 UTC.
