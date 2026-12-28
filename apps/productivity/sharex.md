---
title: ShareX
slug: sharex
category: productivity
summary: Screen capture, recording, annotation, and file-sharing desktop application with configurable upload destinations.
vendor: ShareX Team
website: https://getsharex.com/
chart_aliases:
- source_type: windows
  source_id: 9NBLGGH4Z1SP
  name: ShareX
  identity_source: https://www.microsoft.com/en-us/p/sharex/9nblggh4z1sp
  corroboration_source: https://github.com/ShareX/ShareX/blob/master/ShareX.Setup/MicrosoftStore/AppxManifest.xml
  scope_note: First-party project links the exact Store item; its Microsoft Store MSIX manifest names package identity 19568ShareX.ShareX and root executable ShareX.exe, matching the current catalog package family. Version and architecture are build-time placeholders; verify installed package locally.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store item 9NBLGGH4Z1SP; standalone and portable editions can use the same executable name with different folders.
  source: https://github.com/ShareX/ShareX
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: ShareX.exe
    role: Main Windows Store image from first-party MSIX manifest; require the Store package path
    source: https://github.com/ShareX/ShareX/blob/master/ShareX.Setup/MicrosoftStore/AppxManifest.xml
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\19568ShareX.ShareX_*\ShareX.exe
    role: Store image path derived from first-party manifest and exact Microsoft catalog family
    source: https://github.com/ShareX/ShareX/blob/master/ShareX.Setup/MicrosoftStore/AppxManifest.xml
    source_party: first-party
  - value: C:\Users\*\AppData\Local\Packages\19568ShareX.ShareX_egrzcvs15399j\LocalCache\Roaming\ShareX\
    role: Observed Store-package-specific per-user configuration directory; file activity is a presence lead
    source: https://learn.microsoft.com/en-us/answers/questions/3839600/special-name-for-microsoft-store-app-user-data-loc
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# ShareX

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ShareX). NVD search did not establish an exact CPE for the reviewed ShareX product. Similar names and other editions are excluded.

## Application brief

[ShareX](https://getsharex.com/) captures still images, screen recordings, OCR text, and window regions; users can annotate, save, or upload output through configurable destinations and custom uploaders. The [first-party repository](https://github.com/ShareX/ShareX) links the exact [Microsoft Store item 9NBLGGH4Z1SP](https://apps.microsoft.com/detail/9nblggh4z1sp). This card covers the Windows Store package; portable, direct-download, and Steam builds are separate Windows deployment channels.

## Operating system support

The [project repository](https://github.com/ShareX/ShareX) describes ShareX as a **Windows** application. Only the Windows Store item has reviewed package-specific endpoint evidence here. No native macOS or Linux ShareX release was established; do not reuse the Windows detector on those systems.

## Endpoint footprint

The [first-party Store MSIX manifest](https://github.com/ShareX/ShareX/blob/master/ShareX.Setup/MicrosoftStore/AppxManifest.xml) names package identity `19568ShareX.ShareX`, `Windows.Desktop`, and a root `ShareX.exe` full-trust image. The [Microsoft product catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH4Z1SP?market=US&languages=en-US) currently identifies package family `19568ShareX.ShareX_egrzcvs15399j`, supporting the derived image selector `C:\Program Files\WindowsApps\19568ShareX.ShareX_*\ShareX.exe`. An [independent Microsoft Q&A user observation](https://learn.microsoft.com/en-us/answers/questions/3839600/special-name-for-microsoft-store-app-user-data-loc) places the Store edition's configuration in `C:\Users\<user>\AppData\Local\Packages\19568ShareX.ShareX_egrzcvs15399j\LocalCache\Roaming\ShareX`. The Q&A path is a 2022 observation and may survive uninstall. The checked-in manifest uses build-time version and architecture placeholders, so verify the installed image path and signature on a current Store deployment.

## Network telemetry

ShareX supports many upload targets, including user-specified FTP and cloud services, as described in its [project documentation](https://github.com/ShareX/ShareX). No single destination hostname identifies installation or operation. Inspect configured uploaders, process-to-destination flows, and user consent before treating traffic as expected.

## Signing certificates

The Store catalog has a package identity and publisher certificate name field, but this is not an observed Authenticode leaf for an installed `ShareX.exe`. A certificate subject, issuer, and fingerprint were not verified, so no signer detector is emitted. Verify the installed Store package and executable signature locally.

## Company and iconography

ShareX is an open-source project, and this review did not establish an incorporated vendor founding year or country. The [project site](https://getsharex.com/) and [brand assets page](https://getsharex.com/brand-assets) show the current multicolor ShareX symbol. Icons can be copied and cannot distinguish the official Store package from a lookalike executable.

## Analyst notes

Authorized capture and uploads may legitimately move screenshots, source code, or documents to user-configured destinations. The same capability creates data-loss risk if an uploader is misconfigured or an account is compromised. Investigate the recorded hotkey action, configured uploader, destination, file type, user session, and package family; process name alone is a broad presence lead.

## TPRM intake considerations

**Potential risk.** Screenshots and recordings can include secrets, customer data, and regulated content. ShareX supports unattended hotkeys, custom uploaders, and external scripts, which increases the need for configuration governance.

**Questions and evidence to request.** Confirm approved use, upload destination allowlist, default retention, local capture storage, credential handling for uploaders, script/action controls, network monitoring, update channel, vulnerability response, and revocation or offboarding procedure. Review whether automatic upload is disabled for sensitive workflows.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:16:16Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the official ShareX Microsoft Store package.

## Sources

- [First-party ShareX repository and exact Store link](https://github.com/ShareX/ShareX) (First party; reviewed 2026-12-28 UTC)
- [First-party ShareX command-line and configuration guide](https://getsharex.com/docs/command-line-arguments.html) (First party; reviewed 2026-12-28 UTC)
- [First-party Microsoft Store MSIX manifest with package and executable identities](https://github.com/ShareX/ShareX/blob/master/ShareX.Setup/MicrosoftStore/AppxManifest.xml) (First party; build blueprint scope; reviewed 2026-12-28 UTC)
- [Microsoft catalog package-family record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH4Z1SP?market=US&languages=en-US) (Third party; exact Store identity; reviewed 2026-12-28 UTC)
- [Observed Store per-user path](https://learn.microsoft.com/en-us/answers/questions/3839600/special-name-for-microsoft-store-app-user-data-loc) (Third party; 2022 user report corroborated by current package family; reviewed 2026-12-28 UTC)
- [ShareX brand assets](https://getsharex.com/brand-assets) (First party; reviewed 2026-12-28 UTC)
