---
title: Betterbird
slug: betterbird
category: productivity
summary: Desktop email, calendar, contacts, feeds, and chat client forked from Thunderbird, with additional fixes and interface features.
vendor: Betterbird Project
website: https://www.betterbird.eu/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop bundle eu.betterbird.Betterbird; native tarball, distro, and AppImage builds have different filesystem layouts.
  source: https://flathub.org/api/v2/appstream/eu.betterbird.Betterbird
  source_party: third-party
- name: Windows
  scope: First-party Windows builds exist, but this brief has no reviewed Windows process/path pair and generates no Windows-specific detection.
  source: https://www.betterbird.eu/faq/
  source_party: first-party
- name: macOS
  scope: First-party Mac builds have existed since April 2022, but this brief has no reviewed Mac process/path pair and generates no Mac-specific detection.
  source: https://www.betterbird.eu/faq/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: betterbird
      role: Flatpak launch command and product's native executable within its bundle
      source: https://github.com/flathub/eu.betterbird.Betterbird/blob/master/eu.betterbird.Betterbird.yml
      source_party: third-party
    paths:
    - value: /app/lib/betterbird/betterbird
      role: Product-specific native executable invoked by the reviewed Flatpak wrapper
      source: https://github.com/flathub/eu.betterbird.Betterbird/blob/master/eu.betterbird.Betterbird.yml
      source_party: third-party
    - value: ~/.var/app/eu.betterbird.Betterbird/
      role: Flatpak per-app data and profile root; context only and profile may move when home access is overridden
      source: https://github.com/flathub/eu.betterbird.Betterbird
      source_party: third-party
      detect: false
recent_research: []
---

# Betterbird

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Betterbird). Exact Betterbird search returned no NVD CPE dictionary entry on 2026-12-10. Thunderbird is upstream source, not an interchangeable product CPE.

## Application brief

[Betterbird](https://www.betterbird.eu/) is a fork of Mozilla Thunderbird for IMAP and POP email, calendars, address books, feeds, and chat. The project ships interface changes and bug fixes ahead of or independently from Thunderbird, including multi-line message lists, account color controls, advanced message search, and encrypted-message search. It can connect to organizational mail providers, download attachments, index mail locally, and install extensions. The [Flathub package](https://flathub.org/api/v2/appstream/eu.betterbird.Betterbird) identifies the exact Linux desktop bundle **eu.betterbird.Betterbird** and associates it with the Betterbird Project. A `betterbird` process indicates the client ran; it does not prove a particular mailbox was accessed or a message sent.

## Operating system support

- **Linux:** Reviewed Flathub desktop Flatpak. The [manifest](https://github.com/flathub/eu.betterbird.Betterbird/blob/master/eu.betterbird.Betterbird.yml) declares `command: betterbird` and a native executable under `/app/lib/betterbird/`. The project also lists other Linux distribution channels; paths here apply only to the reviewed Flatpak.
- **Windows:** Betterbird provides Windows builds, according to its [platform FAQ](https://www.betterbird.eu/faq/). Windows binaries reportedly have commercial code signing since February 2026, but no installed Windows process/path pair or signer sample was reviewed here.
- **macOS:** Betterbird's [FAQ](https://www.betterbird.eu/faq/) dates its Mac build to April 2022. The [support page](https://www.betterbird.eu/support/) says Mac binaries are not notarized; this statement is not a measured current signature. No Mac endpoint indicator was promoted.

## Endpoint footprint

The [current Flathub manifest](https://github.com/flathub/eu.betterbird.Betterbird/blob/master/eu.betterbird.Betterbird.yml) launches `betterbird` through a wrapper that executes `/app/lib/betterbird/betterbird`. The [Flathub project's migration guide](https://github.com/flathub/eu.betterbird.Betterbird) puts the default Linux profile under `~/.var/app/eu.betterbird.Betterbird/.thunderbird`; granting broad home access can cause it to use `~/.thunderbird` instead. Both data roots may contain mailbox contents and credentials. The generated Linux presence searches use the product process and bundled image path. Package ID, Flatpak revision, and image path should be checked together because the process name also occurs in native Betterbird distributions.


The publisher also offers **macOS** Betterbird; no current Mac app-bundle executable or signer was reviewed, so only the Linux Flatpak footprint is a generated selector.

## Network telemetry

Betterbird connects to user-configured IMAP, POP, SMTP, CalDAV, CardDAV, RSS, chat, and extension endpoints according to account configuration; no universal product-exclusive destination was verified. Avoid labeling a mail server or Mozilla domain as Betterbird presence. Attribute connections to the reviewed process and use mail-provider logs to determine actual account and data flow. Profile migration or shared Thunderbird accounts can complicate attribution.

## Signing certificates

The [publisher's support page](https://www.betterbird.eu/support/) says Windows builds have used a Certum commercial code-signing certificate since February 2026 and Mac binaries are not notarized. That does not identify a current installed Windows leaf subject, issuer, serial, fingerprint, or Linux Flatpak signer. No certificate or signer-based detection is generated for this Linux package. Verify the Flatpak remote, revision, and local file hashes, and capture Windows and macOS signing evidence separately if those channels are deployed.

## Company and iconography

The [project says Betterbird started in 2021](https://blog.betterbird.eu/2025/09/betterbird-is-listening-to-its-users-and-fast). Its [project-members account](https://blog.betterbird.eu/2025/09/betterbird-project-members-and-hardware) identifies Jörg Knobloch as lead, with contributors and distribution maintainers across platforms. No incorporated company or single founding country was established; `betterbird.eu` is a project domain, not proof of an EU legal entity. The [Flathub listing](https://flathub.org/apps/eu.betterbird.Betterbird) carries a distinct bird-themed icon and publisher label; use the Flatpak ID and repository relationship to distinguish it from Thunderbird, which has its own package identity.

## Analyst notes

Betterbird can share or import a Thunderbird profile, but that does not make a Thunderbird process or folder a Betterbird executable indicator. The manifest's `--persist=.thunderbird` and Flatpak profile mapping are relevant to forensic collection. Release version, extension inventory, and effective Flatpak permissions matter for risk, particularly if a user has overridden sandbox access to home. The current Linux Flatpak manifest is product-specific; Windows and Mac support are documented but their footprint is not yet covered by detections.

## TPRM intake considerations

**Potential risk.** A desktop mail client can store message bodies, attachments, authentication tokens, contacts, and calendar data on the endpoint. Extensions and remote mail providers expand the trust boundary. Betterbird is maintained by a smaller project and imports substantial Thunderbird code; review how upstream security patches are incorporated and how release delays are communicated.

**Questions and evidence to request.** Record the business owner and approved accounts, supported protocols, local mailbox encryption and backup policy, profile location, extension controls, S/MIME and OpenPGP handling, endpoint update route, security-contact and disclosure process, upstream patch tracking, Flatpak permissions, telemetry policy, and offboarding/deletion of cached mail. Validate deployed package ID and version before linking upstream advisories.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:52:23Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security research story was verified as specifically about the **Betterbird desktop client**. General Thunderbird vulnerabilities or email-borne campaigns may be relevant to investigation, but they are not automatically Betterbird product findings without affected-version evidence.

## Sources

- [Betterbird product overview](https://www.betterbird.eu/) (First party)
- [Betterbird platform FAQ](https://www.betterbird.eu/faq/) (First party)
- [Betterbird support and code-signing statements](https://www.betterbird.eu/support/) (First party)
- [Betterbird project-member account](https://blog.betterbird.eu/2025/09/betterbird-project-members-and-hardware) (First party)
- [Betterbird project start statement](https://blog.betterbird.eu/2025/09/betterbird-is-listening-to-its-users-and-fast) (First party)
- [Exact Flathub desktop metadata and icon](https://flathub.org/api/v2/appstream/eu.betterbird.Betterbird) (Third party)
- [Flatpak manifest, command, wrapper and native path](https://github.com/flathub/eu.betterbird.Betterbird/blob/master/eu.betterbird.Betterbird.yml) (Third party)
- [Flatpak profile migration and product directory](https://github.com/flathub/eu.betterbird.Betterbird) (Third party)
- [NVD CPE query](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Betterbird) (Third party)
