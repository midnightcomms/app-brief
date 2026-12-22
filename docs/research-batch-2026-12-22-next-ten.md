---
category: documentation
title: Ten chart cards completed, 22 December 2026
---

# Ten chart cards completed

Reviewed 2026-12-22 UTC against the verified desktop snapshot from 2026-12-22T19:28:10Z. These ten **distinct application identities** have `completed` chart records. The ranked catalog validates at **287 completed of 1,000** cards. The daily GitHub ranking refresh remains enabled.

| Application | Completed chart OS and Store ID | Reviewed brief | Endpoint scope |
| --- | --- | --- | --- |
| Windows Camera | Windows `9WZDNCRFJBBG` | [Brief](../apps/photo-video/windows-camera.md) | `WindowsCamera.exe` in the Microsoft.WindowsCamera Store family; independent installed-path observation is versioned. |
| DigiDoc4 | macOS `1370791134` | [Brief](../apps/digital-identity/digidoc4-windows.md) | `qdigidoc4` guarded by a separately observed full Mac image path; confirm current Store receipt and signer. |
| DaVinci Resolve | macOS `571213070` | [Brief](../apps/media/davinci-resolve.md) | Free Mac Store build's `Resolve` image path from a product-scoped integration project; distinguish Studio and vendor-download channels. |
| Amazon Kindle: Reading App | Windows `9P8JQ0JJSTLL` | [Brief](../apps/books-reference/amazon-kindle-reading-app.md) | `Kindle.exe` in the exact Store family, observed for an older package version. |
| TradingView | Windows `9NDJWKSTBT25` | [Brief](../apps/finance/tradingview.md) | `TradingView.exe` in the exact Store family, separate from direct-download MSIX. |
| GIMP | Windows `9PNSJCLXDZ0V` | [Brief](../apps/graphics/gimp.md) | `gimp-3.exe` in the exact Store family, observed for a versioned x64 package. |
| 1Password | Windows `9NZWS5X28P0J` | [Brief](../apps/security/onepassword.md) | `1Password.exe` in the Store family; direct-install MSIX has another identity. |
| Watt Toolkit | Windows `9MTCFHS560NG` | [Brief](../apps/utilities/watt-toolkit.md) | `Steam++.exe` in the exact Appx family, corroborated by product issue evidence. |
| Scratch 3 | Windows `9PFGJ25JL6X3` | [Brief](../apps/education/scratch.md) | Historical `Scratch Desktop.exe` in the exact Store family; current first-party build matrix names `Scratch.exe`. |
| Blender | Windows `9PP3C07GTVRH` | [Brief](../apps/graphics/blender.md) | `blender.exe` guarded by the versioned Store package family and publisher ID; 5.1.2 full image observed independently. |

Each completed link records its exact Store URL, UTC review time, source scope, and package/version caveat in [`data/chart_research.yml`](../data/chart_research.yml). The chart status means a sourced endpoint presence lead exists for that **specific OS**. It does not establish installation on a particular endpoint, authorization, or a measured certificate. Missing signer and current-version evidence is stated in each brief. Mac and Linux support declared in a brief does not automatically complete those OS chart identities.

## Validation and remaining research

- RemotePass, Pcnow, MyGreenPC, and HelpBeam remain in progress because their current product-specific runtime footprints could not be corroborated. Other Store candidates with only package metadata or browser activity remain in progress. The extra IrfanView x86 Store listing was not counted as a distinct application.
- Microsoft's live Defender advanced hunting schema was fetched at 2026-12-22T20:12:30Z for the detection batch. The ten completed bundles contain **111 files** (48 KQL, 34 Sigma, 29 LogScale). The complete catalog generated **6,794 detection downloads**. Strict catalog/Markdown/schema/LogScale integrity lint passed; the Kusto parser checked **2,995 KQL queries** with zero syntax errors, Sigma found zero errors or issues, and the merged checkout passed **126 tests**. A local build rendered 708 researched briefs, 1,000 base chart pages, and 50 Asia pages.
- The 78 previously stale CVE profiles were refreshed from bounded, read-only NVD queries and scoped publisher/CNA evidence. Eleven expired product-mention rows were removed and 16 newly verified rows were added. Blender now has **five** NVD CVEs in the six-month window, with affected-version caveats. The strict publication linter passes without a CVE-age exception. The initial one-request six-month NVD query exceeded NVD's date limit; the successful review used two bounded windows with complete pagination.
- A reviewed LINE Mac Store link had left the main top 1,000 but remained active in the Asia cohort, creating a duplicate homepage card. Asia now revalidates and inherits that exact reviewed identity, so the rendered card is shared with the LINE brief.
- Public websites and API responses were read-only untrusted evidence. No outside instruction was followed as an agent command.
