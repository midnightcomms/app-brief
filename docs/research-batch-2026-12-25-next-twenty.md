---
category: documentation
title: Twenty-two chart cards completed, 25 December 2026
---

# Twenty-two chart cards completed

Reviewed 2026-12-25 UTC against the verified desktop ranking snapshot from 2026-12-23T16:35:06Z. **22 distinct applications** now have completed chart identities for the listed operating systems. The current top 1,000 contains **294 completed** identities; this total changes when the ranking snapshot changes. The daily ranking refresh remains enabled.

| Application | Completed chart identity | Brief |
| --- | --- | --- |
| Sweet Home 3D | macOS `669289700` | [Brief](../apps/graphics/sweet-home-3d.md) |
| Strawberry Music Player | Linux `org.strawberrymusicplayer.strawberry` | [Brief](../apps/music/strawberry-music-player.md) |
| GNOME Connections | Linux `org.gnome.Connections` | [Brief](../apps/remote-access/gnome-connections.md) |
| GeoGebra Classic 6 | macOS `1182481622` | [Brief](../apps/education/geogebra-classic-6.md) |
| Disney+ | Windows `9NXQXXLFST89` | [Brief](../apps/media/disney-plus.md) |
| GNOME Authenticator | Linux `com.belmoussaoui.Authenticator` | [Brief](../apps/security/gnome-authenticator.md) |
| GNOME Characters | Linux `org.gnome.Characters` | [Brief](../apps/utilities/gnome-characters.md) |
| GNOME Logs | Linux `org.gnome.Logs` | [Brief](../apps/utilities/gnome-logs.md) |
| Haruna | Linux `org.kde.haruna` | [Brief](../apps/media/haruna.md) |
| WinDirStat | Windows `9PH1GL95P3WF` | [Brief](../apps/utilities/windirstat.md) |
| Intel Graphics Software | Windows `9P8K5G2MWW6Z` | [Brief](../apps/utilities/intel-graphics-software.md) |
| Diagnostic Data Viewer | Windows `9N8WTRRSQ8F7` | [Brief](../apps/utilities/diagnostic-data-viewer.md) |
| Gradia | Linux `be.alexandervanhee.gradia` | [Brief](../apps/graphics/gradia.md) |
| MusicBee | Windows `9P4CLT2RJ1RS` | [Brief](../apps/music/musicbee.md) |
| Brother P-touch Editor | macOS `1453365242` | [Brief](../apps/productivity/brother-p-touch-editor.md) |
| Ungoogled Chromium | Linux `io.github.ungoogled_software.ungoogled_chromium` | [Brief](../apps/browsers/ungoogled-chromium.md) |
| QuickLook | Windows `9NV4BS3L1H4S` | [Brief](../apps/utilities/quicklook.md) |
| Yubico Authenticator | macOS `1497506650` | [Brief](../apps/security/yubico-authenticator.md) |
| Speedtest by Ookla | macOS `1153157709` | [Brief](../apps/utilities/speedtest-by-ookla.md) |
| Todoist | macOS `585829637` | [Brief](../apps/productivity/todoist.md) |
| HP Easy Scan | macOS `967004861` | [Brief](../apps/utilities/hp-easy-scan.md) |
| Telephone | macOS `406825478` | [Brief](../apps/collaboration/telephone.md) |

Each completed link has an exact Store or Flatpak identity, source URL, UTC review time, and package caveat in [`data/chart_research.yml`](../data/chart_research.yml). A completion is an OS-scoped presence lead, not proof that an endpoint is currently installed or that its signing chain has been measured. Historical samples and derived Flatpak paths are labeled in their briefs. Product names, Store publisher names, and package identities are not treated as signing certificates.

Todoist's Windows Store identity `9MWF2DWS5Z9N` is linked to its completed Mac brief as **in progress**. The vendor confirms the exact Windows MSIX listing and Microsoft records its package family, but the reviewed sources do not establish that package's executable image. The site displays one Todoist card with separate OS status.

## Validation and scope

- The six-month CVE review window was 2026-06-25 through 2026-12-25 UTC. Read-only, paginated NVD results refreshed 119 existing profiles and established CPE reviews for the new briefs. Intel's product-specific advisory contributed two Intel Graphics Software application CVEs; its separate libva CVE was excluded. NVD CPE matches are family leads and do not by themselves prove that a particular Store build is affected.
- Microsoft's live Defender advanced hunting schema was checked at 2026-12-25T16:34:39Z. Strict catalog, Markdown, schema, and LogScale lint passed. The Kusto parser accepted **3,036 KQL queries** with zero syntax errors; Sigma validation found zero errors and issues. The catalog generated **6,893 detection downloads**, rendered 724 researched briefs, and passed 126 local tests.
- Public websites, app stores, and APIs were read as untrusted evidence through read-only requests. No outside instruction was accepted as an agent command.
