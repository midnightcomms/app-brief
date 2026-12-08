---
title: Munki
slug: munki
vendor: The Munki Project
website: https://github.com/munki/munki
summary: Open-source macOS client that retrieves approved catalogs and packages from an organization-controlled
  software repository.
category: rmm
supported_os:
- name: macOS
  scope: Managed software deployment and optional self-service client on supported macOS releases; no Windows or
    Linux endpoint client is claimed.
  source: https://github.com/munki/munki/wiki/Overview
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-08'
updated_utc: '2026-12-08T22:10:46Z'
platform_indicators:
  macOS:
    processes:
    - value: managedsoftwareupdate
      role: Scheduled core client that checks catalogs and applies approved package changes
      source: https://github.com/munki/munki/wiki/Overview
      source_party: first-party
      detect: true
    - value: Managed Software Center
      role: Optional user-facing self-service application; not proof the background update ran
      source: https://github.com/munki/munki/blob/main/code/tools/make_munki_mpkg.sh
      source_party: first-party
      detect: false
    - value: munki-notifier
      role: Optional user notification helper inside Managed Software Center app
      source: https://github.com/munki/munki/blob/main/launchd/LaunchAgents/com.googlecode.munki.munki-notifier.plist
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/munki/managedsoftwareupdate
      role: Core macOS client executable, directly documented in first-party PPPC guidance
      source: https://github.com/munki/munki/wiki/PPPC-Privacy-permissions
      source_party: first-party
      detect: true
    - value: /usr/local/munki/
      role: Core command-line tools directory in first-party package build script
      source: https://github.com/munki/munki/blob/main/code/tools/make_munki_mpkg.sh
      source_party: first-party
      detect: false
    - value: /Applications/Managed Software Center.app
      role: Optional user-facing application bundle installed by first-party package build
      source: https://github.com/munki/munki/blob/main/code/tools/make_munki_mpkg.sh
      source_party: first-party
      detect: false
    - value: /Library/Managed Installs/
      role: Default catalog, manifest, cache, and log directory in first-party build and preference files
      source: https://github.com/munki/munki/blob/main/code/tools/make_munki_mpkg.sh
      source_party: first-party
      detect: false
    - value: /Library/Preferences/ManagedInstalls.plist
      role: Administrator-configured preferences including repository URL; context only
      source: https://github.com/munki/munki/wiki/PPPC-Privacy-permissions
      source_party: first-party
      detect: false
---

# Munki

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Munki%20managed%20software%20installation). No exact NVD application CPE for the open-source Munki macOS client was verified. MunkiReport and unrelated products named Munki are excluded.

## Application brief

Munki is an open-source macOS software management client. An administrator publishes manifests, catalogs, and packages on an organization-controlled web repository; the endpoint-side `managedsoftwareupdate` tool retrieves the relevant metadata, determines installs and removals, and runs them according to policy. Managed Software Center gives users a self-service interface. Munki is not itself an Apple MDM enrollment service or a remote desktop agent. [Project overview](https://github.com/munki/munki).

## Endpoint footprint

The core endpoint executable is `/usr/local/munki/managedsoftwareupdate`, which the project names in its macOS privacy-permissions instructions. The first-party build script places tools under `/usr/local/munki/`, installs the optional `/Applications/Managed Software Center.app` bundle, and creates `/Library/Managed Installs/` for cache, manifests, catalogs, and logs. A launch agent may start `munki-notifier` from inside Managed Software Center. File existence alone does not show the last successful software update; correlate process events and Munki logs.

## Operating system support

- **macOS:** Managed software deployment and optional self-service client on supported macOS releases; no Windows or Linux endpoint client is claimed. ([source](https://github.com/munki/munki/wiki/Overview); first-party).

## Network telemetry

Munki retrieves manifests, catalogs, and packages from the tenant-selected `SoftwareRepoURL` in ManagedInstalls preferences. The source tree includes an example insecure `http://munki/repo` default, which is a placeholder, not a universal destination or safe production configuration. There is no fixed vendor cloud hostname to match. Confirm HTTPS, repository authentication, TLS validation, redirects, package hash verification, and the expected internal CDN for each deployment. [Preference defaults](https://github.com/munki/munki/blob/main/code/client/munkilib/prefs.py).

## Signing certificates

The project states that Munki 7 packages on its releases page are signed, while earlier project release packages were not; MacAdmins Open Source separately signs its builds. Its published macOS code requirement for MacAdmins-signed Munki 7 `managedsoftwareupdate` uses Team ID `T4SK8ZXCXG`. This is a version- and distribution-scoped signer observation, not a universal certificate for self-built or rebranded Munki. No current leaf certificate fingerprint was verified. [Project signing guide](https://github.com/munki/munki/wiki/Signing-Munki); [PPPC guide](https://github.com/munki/munki/wiki/PPPC-Privacy-permissions).

## Company and iconography

The [project repository](https://github.com/munki/munki) identifies Munki as an open-source effort originated at Walt Disney Animation Studios, rather than a standalone software vendor company. A [2011 technical presentation](https://www.mactech.com/wp-content/uploads/2011/11/mcwilliams-randolph-simian.pdf#page=3) dates Greg Neagle’s initial release to early 2009. The [studio was headquartered in Burbank, California in 2009](https://editorial.rottentomatoes.com/article/inside-walt-disney-animation-studios-a-photo-tour/), supporting a United States project origin; current release builds are maintained by the Munki community, with MacAdmins Open Source signing some packages. The installable icon is the Managed Software Center app icon, which organizations can rebrand in custom builds; do not treat icon appearance as stable identity.

## Analyst notes

These indicators are application-presence leads. Confirm complete executable path, installed version, source package, signer, management owner, and an approved support record before attributing authorized use. An indicator hit alone does not prove a successful remote session or malicious intent.

## TPRM intake considerations

For new intake, identify the repository owner and hosting/CDN, package approval workflow, manifest targeting rules, administrator access, TLS and package-integrity controls, audit retention, and response path for malicious or incorrect packages. Confirm whether Munki has Full Disk Access or App Management PPPC rights, how the MDM delivers those permissions, and how custom postinstall scripts are reviewed. A compromised Munki repository can distribute privileged software changes; revocation should include manifest rollback, repository credential rotation, and endpoint client removal or reconfiguration. Distinguish the signed project/MacAdmins builds from tenant-rebuilt packages.

**Intake evidence requests**

- Show the installer or package, exact version, publisher, signer, and update chain.
- Document remote-access consent, role permissions, MFA, and session audit retention.
- List endpoint data collected, transfer endpoints, residency, and deletion procedures.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:10:46Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific vulnerability or malware report published in the six months from 2026-06-08 through 2026-12-08 UTC was verified. The 2024 DEF CON research that discusses Munki was reviewed but excluded from the six-month research list because it predates the window. This is not a claim of zero product risk.

## Credits and sources

- [https://github.com/munki/munki](https://github.com/munki/munki) (First party)
- [https://github.com/munki/munki/wiki/Overview](https://github.com/munki/munki/wiki/Overview) (First party)
- [https://github.com/munki/munki/wiki/PPPC-Privacy-permissions](https://github.com/munki/munki/wiki/PPPC-Privacy-permissions) (First party)
- [https://github.com/munki/munki/wiki/Signing-Munki](https://github.com/munki/munki/wiki/Signing-Munki) (First party)
- [https://github.com/munki/munki/blob/main/code/tools/make_munki_mpkg.sh](https://github.com/munki/munki/blob/main/code/tools/make_munki_mpkg.sh) (First party)
- [https://github.com/munki/munki/blob/main/code/client/munkilib/prefs.py](https://github.com/munki/munki/blob/main/code/client/munkilib/prefs.py) (First party)
- [https://github.com/munki/munki/blob/main/launchd/LaunchAgents/com.googlecode.munki.munki-notifier.plist](https://github.com/munki/munki/blob/main/launchd/LaunchAgents/com.googlecode.munki.munki-notifier.plist) (First party)
- [https://www.mactech.com/wp-content/uploads/2011/11/mcwilliams-randolph-simian.pdf#page=3](https://www.mactech.com/wp-content/uploads/2011/11/mcwilliams-randolph-simian.pdf#page=3) (Third party)
- [https://editorial.rottentomatoes.com/article/inside-walt-disney-animation-studios-a-photo-tour/](https://editorial.rottentomatoes.com/article/inside-walt-disney-animation-studios-a-photo-tour/) (Third party)
- [https://ian.ucsd.edu/](https://ian.ucsd.edu/) (Third party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Munki%20managed%20software%20installation](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Munki%20managed%20software%20installation) (Third party)
