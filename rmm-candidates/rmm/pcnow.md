---
title: Pcnow
slug: pcnow
category: rmm
status: in-progress
source_category: RMM
source_party: third-party
source: LOLRMM
source_names:
- Pcnow
source_urls:
- https://lolrmm.io/tools/pcnow/
source_record_count: 1
identity_evidence:
- url: https://www.websense.com/content/support/library/web/v78/transition_kit/protocol_filter_worksheet.pdf
  party: third-party
identity_reviewed_utc: '2026-12-08T22:07:37Z'
source_supported_os_claims: []
updated: '2026-12-22'
updated_utc: '2026-12-22T19:54:29Z'
---

# Pcnow

## Research status

WebEx PCNow was a Cisco WebEx remote-computer access service with desktop control, file access, backup, and guest support. Cisco's historical announcements establish Windows and Mac host access. A third-party inventory documents one Windows **Remote Printer component**, but does not establish the core PCNow agent or the Mac host package. This remains an in-progress research lead with no downloadable detection templates. Component observations below are not approved PCNow host detections.

## Independent identity evidence

- [Websense protocol worksheet](https://www.websense.com/content/support/library/web/v78/transition_kit/protocol_filter_worksheet.pdf) (Third party; 2013): lists WebEx PCNow in the remote-access category.
- [Cisco WebEx PCNow Mac announcement](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2008/m01/webex-pcnow-provides-remote-access-for-the-apple-mac.html) (First party; 2008): explicitly describes PC-to-PC, PC-to-Mac, Mac-to-PC, and Mac-to-Mac connections.
- [Cisco WebEx PCNow service announcement](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2008/m10/cisco-webex-pcnow-brings-the-power-of-the-cloud-directly-to-users.html) (First party; 2008): describes remote agent installation, desktop access, and backup.

## Product and endpoint research

| Scope | Finding | Evidence limit |
| --- | --- | --- |
| Windows Remote Printer add-on | An installed inventory reports `mwcliun.exe` at `C:\ProgramData\webex\mwcliun.exe`, published by Cisco WebEx LLC. | This is a separate PCNow Remote Printer component, not proof of the core remote-access agent or every PCNow install. |
| Core Windows agent | LOLRMM lists `pcnmgr.exe` and `webexpcnow.exe`. | No independent package, path, signature, or version mapping was found for these names. |
| Mac host | Cisco confirms Mac-to-Mac and PC-to-Mac access. | The host bundle name, executable, installed path, and signer were not independently verified. |
| Network | Historical service URL was `pcnow.webex.com`. | A service page is not a validated endpoint destination; no current DNS, TLS, or port behavior was verified. |

The component evidence is [Should I Remove It: WebEx PCNow Remote Printer](https://www.shouldiremoveit.com/WebEx-PCNow-Remote-Printer-35058-program.aspx) (Third party). It is useful for scoped manual investigation, but using `mwcliun.exe` alone would conflate a print add-on with the remote-control agent. The LOLRMM network field contains a PCMag article URL rather than a destination; it should not become a network query.

## Publisher and lifecycle

The historical publisher was **Cisco WebEx**. The first-party releases date to 2008. Current Webex products and binaries must not be substituted for PCNow without version-specific evidence. The present support and distribution status of the PCNow host software is unverified.

## Source-listed operating systems

LOLRMM does not record an OS. Cisco's first-party 2008 announcement verifies historical **Windows and macOS** host capability. It does not establish support for current OS versions. Linux host support was not found.

## Next research steps

Locate versioned Windows and Mac PCNow host packages or Cisco deployment manuals. Map the remote-access agent's processes, bundle and install paths, signatures, and communication endpoints separately from the Remote Printer add-on. Review six-month threat and CVE mapping only against PCNow, then run all publication gates.

## Credits and sources

- [LOLRMM source record](https://lolrmm.io/tools/pcnow/) (Third party)
- [Cisco WebEx PCNow Mac announcement](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2008/m01/webex-pcnow-provides-remote-access-for-the-apple-mac.html) (First party)
- [Cisco WebEx PCNow service announcement](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2008/m10/cisco-webex-pcnow-brings-the-power-of-the-cloud-directly-to-users.html) (First party)
- [Websense remote-access classification](https://www.websense.com/content/support/library/web/v78/transition_kit/protocol_filter_worksheet.pdf) (Third party)
- [Remote Printer component inventory](https://www.shouldiremoveit.com/WebEx-PCNow-Remote-Printer-35058-program.aspx) (Third party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
- [LOLRMM Apache-2.0 license](../../licenses/LOLRMM-LICENSE.txt) (Third party)

Research reviewed 2026-12-22 19:54 UTC.
