---
title: Anki
slug: anki
category: education
summary: Desktop spaced-repetition flashcard authoring and review client with local collections, media, add-ons, and optional AnkiWeb sync.
vendor: Ankitects Pty Ltd
website: https://apps.ankiweb.net/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Reviewed desktop Flatpak net.ankiweb.Anki; its launch path and data root do not describe native Linux installers.
  source: https://flathub.org/api/v2/appstream/net.ankiweb.Anki
  source_party: third-party
- name: Windows
  scope: First-party Windows release; no Windows build process/path pair was reviewed for this card.
  source: https://apps.ankiweb.net/
  source_party: first-party
- name: macOS
  scope: First-party macOS release; no Mac app-bundle process/path pair was reviewed for this card.
  source: https://apps.ankiweb.net/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: anki
      role: Anki desktop Flatpak launch command; pair with the reviewed Flatpak image path because the name alone is ambiguous.
      source: https://github.com/flathub/net.ankiweb.Anki/blob/master/net.ankiweb.Anki.yaml
      source_party: third-party
      command_line_marker: /app/bin/anki
      require_marker: true
    paths:
    - value: /app/bin/anki
      role: Exact Flatpak Anki Python entry point observed in a runtime stack trace; investigate with the Flathub package identity.
      source: https://github.com/flathub/net.ankiweb.Anki/issues/318
      source_party: third-party
      detect: false
    - value: ~/.var/app/net.ankiweb.Anki/
      role: Flatpak-scoped user data root containing the default collection and profile; context only, may be overridden.
      source: https://github.com/ankitects/anki/blob/main/docs-site/manual/files.mdx
      source_party: first-party
      detect: false
recent_research:
- title: Improper output encoding in Anki JavaScript dialogs can lead to code execution
  url: https://github.com/ankitects/anki/security/advisories/GHSA-3rcg-pf7w-gcx9
  published_utc: '2026-12-02'
  scope_note: A malicious flashcard deck can supply a link in an alert or confirm dialog; affected through 26.9.4, fixed in 26.9.5. No CVE assigned in the reviewed advisory.
- title: Anki macOS Show in Folder AppleScript injection
  url: https://github.com/ankitects/anki/security/advisories/GHSA-gfvm-4968-jp9m
  published_utc: '2026-11-04'
  scope_note: Malicious deck media path can trigger code execution when a Mac user selects Show in Folder; 24.10 through 26.09.3 affected, 26.09.4 patched. No CVE assigned.
- title: Anki malicious APKG iframe code execution
  url: https://github.com/ankitects/anki/security/advisories/GHSA-j9v5-m549-cg6c
  published_utc: '2026-11-04'
  scope_note: Project advisory for imported deck content; affects through 26.09.3 and patched in 26.09.4. No CVE assigned in the reviewed record.
- title: Anki local HTTP server directory traversal
  url: https://github.com/ankitects/anki/security/advisories/GHSA-78wr-2gg2-4hqg
  published_utc: '2026-07-27'
  scope_note: CVE-2026-64677 concerns read access to local files through Anki's local HTTP server in versions before 25.09.3; check deployed version and exposure conditions.
---

# Anki

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:ankiweb:anki:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Anki). Historical NVD dictionary entries name the Ankiweb Anki application family. The family CPE does not establish current Flatpak version mapping, and recent product-specific CVEs are not returned by bounded CPE-family CVE queries.

## Application brief

[Anki](https://apps.ankiweb.net/) lets users create, import, schedule, and review flashcards using spaced repetition. Desktop decks contain note fields, rich text, images, audio, custom card templates, and sometimes JavaScript. The Qt/Python client stores collections locally, can sync them through AnkiWeb, and accepts separately installed add-ons. The [Flathub appstream record](https://flathub.org/api/v2/appstream/net.ankiweb.Anki) identifies the exact Linux desktop package **`net.ankiweb.Anki`**, not a mobile app or the AnkiWeb browser service. A launched process proves local client execution; it does not establish that a specific deck was imported or that sync occurred.

## Operating system support

The [publisher distributes desktop builds](https://apps.ankiweb.net/) for **Windows, macOS, and Linux**. This card's endpoint detection is scoped to the Linux Flatpak. The [Flathub manifest](https://github.com/flathub/net.ankiweb.Anki/blob/master/net.ankiweb.Anki.yaml) sets `command: anki`; a [Flatpak runtime trace](https://github.com/flathub/net.ankiweb.Anki/issues/318) shows its entry point at `/app/bin/anki`. Native Linux packages, Windows installers, and macOS bundles have different paths; their presence is not inferred from this Flatpak pair.

## Endpoint footprint

The reviewed Linux process is **`anki`** and the observed same-package entry point is **`/app/bin/anki`**. The [Anki manual](https://github.com/ankitects/anki/blob/main/docs-site/manual/files.mdx) documents Flatpak collection storage at **`~/.var/app/net.ankiweb.Anki/data/Anki2/`**. Profiles include decks, media, revision history and add-on state. The process name can collide with native installs and unrelated commands; require the Flatpak path marker, then corroborate the package ID, Flatpak ref, actual process image, and user profile on the host. The profile folder is investigative context, not a standalone application detection.


For **macOS**, the publisher distributes Anki, but this review did not establish a matching current Mac bundle process and path. Verify the installed app before creating a macOS presence selector.

## Network telemetry

Anki may connect to [AnkiWeb](https://ankiweb.net/) for optional synchronization, to shared-deck and add-on services when requested, and to URLs embedded in card media or add-ons. Its embedded interface also exposes a local loopback HTTP service; a [Flatpak runtime trace](https://github.com/flathub/net.ankiweb.Anki/issues/318) shows `127.0.0.1` on a session-dependent port. There is no product-exclusive remote destination in this review. Attribute outbound requests to the Anki process and distinguish sync from deck-provided content or add-on traffic. The local server's origin controls are central to several recent advisories.

## Signing certificates

The first-party [forum response](https://forums.ankiweb.net/t/malwarebytes-flagging-anki-on-windows-11/64002) says the Windows release is signed by **Ankitects Pty Ltd**; this is a **Windows-channel signer name**, not a sampled current certificate leaf or Linux Flatpak signer. No subject serial, thumbprint, or Flathub binary signature was independently measured here, so signer detections are not generated. Verify the installed Flatpak remote and revision, or capture a local Windows signature before using certificate fields in a hunt.

## Company and iconography

Anki was developed by **Damien Elmes**; the [Australian Business Register](https://abr.business.gov.au/ABN/View/75602942227) identifies **Ankitects Pty Ltd** as an Australian private company active from **19 November 2014**, based in New South Wales. This legal date is distinct from Anki's earlier project history. The [publisher announced a stewardship transition toward AnkiHub in 2026](https://forums.ankiweb.net/t/ankis-growing-up/68610); assess current contractual and support ownership rather than assuming the transfer is complete. The [Flathub listing](https://flathub.org/apps/net.ankiweb.Anki) uses Anki's blue star icon. Match the Flatpak ID and publisher provenance; icons and the short name alone are insufficient identity evidence.

## Analyst notes

Anki's threat surface includes imported `.apkg` packages, user-authored HTML/JavaScript, add-ons, media paths, the embedded webview, and a loopback HTTP server. Recent project advisories show that seemingly local deck content can cross into filesystem access or code execution. The reviewed Flatpak manifest builds a packaged Python/Qt client; do not transfer Windows signer or native Linux paths to it. Check actual Anki version and Flatpak revision when assessing the advisories, and retain the imported deck or add-on source for investigation.

## TPRM intake considerations

**Potential risk.** Collections may contain employee, patient, customer, or proprietary learning material. Optional sync moves that data to an account service; third-party shared decks and add-ons can introduce code and external network requests. Several 2026 disclosures involve untrusted deck content reaching local APIs, files, or OS execution, making patch governance and content sourcing material for intake.

**Questions and evidence to request.** Record the business owner and approved use, legal contracting/support entity during the stewardship change, data classes in decks, AnkiWeb sync region and retention, account and MFA policy, allowed add-ons and deck sources, backup and deletion approach, Flatpak permissions and override policy, installed version/update owner, security contact and advisory SLA, and response procedure for a malicious imported deck. Confirm Windows and Mac installer signatures separately if those builds are deployed.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T14:01:15Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-64677](https://nvd.nist.gov/vuln/detail/CVE-2026-64677) | 2026-08-06 | Anki local HTTP server path traversal can expose local files through malicious deck scripts or origin-bypass conditions before version 25.09.3. | 5.9 (v4.0, MEDIUM) |
| [CVE-2026-59153](https://nvd.nist.gov/vuln/detail/CVE-2026-59153) | 2026-07-07 | Insufficient origin validation on Anki's local HTTP server can permit cross-origin requests with side effects before version 25.09.3. | 2.1 (v4.0, LOW) |
| [CVE-2026-58266](https://nvd.nist.gov/vuln/detail/CVE-2026-58266) | 2026-07-07 | Iframe user scripts in Anki's editor can access the internal localhost API before version 25.09.4. | 6.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

The [December JavaScript-dialog code-execution advisory](https://github.com/ankitects/anki/security/advisories/GHSA-3rcg-pf7w-gcx9), [November macOS Show in Folder code-execution advisory](https://github.com/ankitects/anki/security/advisories/GHSA-gfvm-4968-jp9m), and [November malicious APKG iframe advisory](https://github.com/ankitects/anki/security/advisories/GHSA-j9v5-m549-cg6c) all concern imported deck content and had no CVE assigned in the reviewed records. The [July local HTTP directory-traversal advisory](https://github.com/ankitects/anki/security/advisories/GHSA-78wr-2gg2-4hqg) corresponds to CVE-2026-64677. These are vulnerability disclosures, not evidence of exploitation on a particular endpoint. No six-month malware campaign specifically using the official Anki desktop client was verified in this review.

## Sources

- [Anki desktop distribution and project identity](https://apps.ankiweb.net/) (First party)
- [Anki manual, platform files and Flatpak profile](https://github.com/ankitects/anki/blob/main/docs-site/manual/files.mdx) (First party)
- [Exact Flathub desktop package and icon](https://flathub.org/api/v2/appstream/net.ankiweb.Anki) (Third party)
- [Flatpak launch command and packaged build](https://github.com/flathub/net.ankiweb.Anki/blob/master/net.ankiweb.Anki.yaml) (Third party)
- [Observed Flatpak entry-point path and loopback service](https://github.com/flathub/net.ankiweb.Anki/issues/318) (Third party)
- [Australian Business Register record for Ankitects Pty Ltd](https://abr.business.gov.au/ABN/View/75602942227) (Third party, government register)
- [Anki publisher stewardship statement](https://forums.ankiweb.net/t/ankis-growing-up/68610) (First party)
- [Anki Windows signer statement](https://forums.ankiweb.net/t/malwarebytes-flagging-anki-on-windows-11/64002) (First party)
- [Anki project security advisories](https://github.com/ankitects/anki/security) (First party)
- [NVD Anki CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Anki) (Third party)
