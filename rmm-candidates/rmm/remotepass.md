---
title: RemotePass
slug: remotepass
category: rmm
status: in-progress
source_category: RMM
source_party: third-party
source: LOLRMM
source_names:
- RemotePass
source_urls:
- https://lolrmm.io/tools/remotepass/
source_record_count: 1
identity_evidence:
- url: https://www.getthe.be/images/GERTSMETS_PORTFOLIO_LR.pdf
  party: third-party
identity_reviewed_utc: '2026-12-08T22:07:37Z'
source_supported_os_claims:
- Windows
updated: '2026-12-22'
updated_utc: '2026-12-22T19:54:29Z'
---

# RemotePass

## Research status

RemotePass Access was a Windows remote-support product for help desks, with screen control, file transfer, chat, session recording, and client reconnection. The historical product identity and one client process are independently documented. A current product package, install path, signer, and service endpoints have not been established. This remains an in-progress research lead with no downloadable detection templates. The endpoint observations below are research context, not approved detection selectors.

## Independent identity evidence

- [Portfolio mentioning RemotePass Access](https://www.getthe.be/images/GERTSMETS_PORTFOLIO_LR.pdf) (Third party; identity review recorded 2026-12-08)
- [RemotePass Access 5.0 product listing](https://www.softpile.com/remotepass-access) (Third party; 2007): identifies RemotePass Technologies, Windows, and the client screen-output process `RPwHostScr.exe`.
- [RemotePass release and company history](https://www-openpr-de.b-cdn.net/news/65601/Zugriff-auf-jeden-PC-weltweit-innerhalb-von-10-Sekunden.html) (Third party; 2005): reports the first Access release in 2005 and company founding in June 2001 in Turnhout, Belgium.

## Product and endpoint research

| Scope | Finding | Evidence limit |
| --- | --- | --- |
| Windows client | `RPwHostScr.exe` sent the client's screen output and was restarted by a monitor if it stopped. | Independently described for a historical release; installed path, hash, version range, and signer were not documented. |
| Other names | LOLRMM also lists `remotepass-access.exe` and `rpaccess.exe`. | No independent package or execution evidence found for these names; they are not detection selectors. |
| Network | The original product used an Internet gateway. | No product-specific hostname, port, or currently controlled destination was verified. |

## Publisher and domain boundary

The historical product was attributed to **RemotePass Technologies**; the 2005 release reports a Belgian company founded in 2001. The present [remotepass.com company](https://newsroom.remotepass.com/about/) describes a global employment and payroll platform founded in 2020. Its domain and company details must not be attributed to the older remote-support product or used as a network indicator for it.

## Source-listed operating systems

LOLRMM lists Windows. The independent 2007 product listing also says Windows. No macOS or Linux host package was verified.

## Next research steps

Obtain a trustworthy RemotePass Access package or vendor technical guide tied to a version; establish the full Windows process tree, installation paths, signer and gateway hostname from that package or scoped telemetry. Recheck current domain ownership before considering network detections. Then review six-month threat and CVE mapping and run all publication gates.

## Credits and sources

- [LOLRMM source record](https://lolrmm.io/tools/remotepass/) (Third party)
- [Softpile historical product listing](https://www.softpile.com/remotepass-access) (Third party)
- [OpenPR historical company release](https://www-openpr-de.b-cdn.net/news/65601/Zugriff-auf-jeden-PC-weltweit-innerhalb-von-10-Sekunden.html) (Third party)
- [Current RemotePass company description](https://newsroom.remotepass.com/about/) (First party; unrelated current product)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
- [LOLRMM Apache-2.0 license](../../licenses/LOLRMM-LICENSE.txt) (Third party)

Research reviewed 2026-12-22 19:54 UTC.
