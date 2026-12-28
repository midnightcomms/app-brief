---
title: LanScan
slug: lanscan
category: networking
summary: macOS network discovery and inventory tool that probes local or selected address ranges and resolves device names.
vendor: iwaxx Sarl
website: https://www.iwaxx.com/lanscan/
chart_aliases:
- source_type: macos
  source_id: '472226235'
  name: LanScan
  identity_source: https://apps.apple.com/us/app/lanscan/id472226235
  corroboration_source: https://itunes.apple.com/lookup?id=472226235&country=us
  scope_note: Apple lookup ties this exact Mac item to com.iwaxx.LanScan and iwaxx Sarl; independent inspected v6.5.8 Info.plist has the same bundle ID, executable LanScan, and bundle name LanScan. Path is bundle-layout-derived from that historical build; verify current v8 package locally.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 472226235, bundle ID com.iwaxx.LanScan; the current item requires macOS 12 or later.
  source: https://itunes.apple.com/lookup?id=472226235&country=us
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: LanScan
      role: Main executable from an inspected older Mac bundle with exact App Store bundle ID
      source: https://develop.doesitarm.com/app/lanscan/
      source_party: third-party
    paths:
    - value: /Applications/LanScan.app/Contents/MacOS/LanScan
      role: Main image path derived from inspected exact-bundle name and CFBundleExecutable
      source: https://develop.doesitarm.com/app/lanscan/
      source_party: third-party
recent_research: []
---

# LanScan

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LanScan). NVD search did not establish an exact CPE for the reviewed LanScan product. Similar names and other editions are excluded.

## Application brief

[LanScan](https://www.iwaxx.com/lanscan/) inventories reachable devices and their addresses, names, and vendors. The current [Mac App Store listing](https://apps.apple.com/us/app/lanscan/id472226235) describes automatic interface detection, ARP and IP range scans, DNS/mDNS/SMB names, ping state, TCP port scanning, and table export. [Apple's exact-item lookup](https://itunes.apple.com/lookup?id=472226235&country=us) binds item `472226235` to `com.iwaxx.LanScan` and seller iwaxx Sarl. Port scanning is a user-selected feature, not proof of unauthorized activity.

## Operating system support

The charted application is a **macOS** desktop app; the current Apple item requires macOS 12 or later. The inspected historical v6.5.8 binary was a universal Intel/Apple Silicon build, but current architecture support should be checked on the installed v8 package. No Windows or Linux LanScan package was verified for this product.

## Endpoint footprint

An [independent inspection of v6.5.8](https://develop.doesitarm.com/app/lanscan/) records `CFBundleIdentifier=com.iwaxx.LanScan`, `CFBundleName=LanScan`, and `CFBundleExecutable=LanScan`. The resulting conventional image path is `/Applications/LanScan.app/Contents/MacOS/LanScan` when the app is installed in the system Applications directory. Apple identifies the same bundle ID for the current Store item. This is a historical bundle inspection plus path derivation, not a current v8 filesystem scan; verify actual bundle location, executable name, and signature before enforcing a detector. The [vendor documentation](https://docs.debookee.com/en/latest/lanscan.html) describes scan traffic and does not identify any durable per-user application data folder, so none is asserted.

## Network telemetry

The [vendor's protocol guide](https://docs.debookee.com/en/latest/lanscan.html) describes ARP, ICMP, DNS, mDNS, and SMB for discovery; on remote routed ranges it says ARP is unavailable and only ICMP probes are used. The [current Store description](https://apps.apple.com/us/app/lanscan/id472226235) adds optional TCP port scans. Expect short bursts to selected LAN or configured range addresses, potentially mDNS multicast, name-resolution requests, and port probes. These protocols are shared by many tools and normal system behavior; attribute them to the reviewed app process and user-selected scan scope. No product-exclusive remote hostname was verified.

## Signing certificates

Apple identifies **iwaxx Sarl** as seller, but no current Mac App Store signing Team ID, certificate leaf, or fingerprint was sampled. Validate `com.iwaxx.LanScan` and its installed code signature before creating signer detections.

## Company and iconography

The [vendor page](https://www.iwaxx.com/lanscan/) describes iwaxx as a small maker of technical Mac applications. A [Swiss commercial-register aggregator](https://ranq.ch/fr/entreprises/iwaxx-sarl) lists iwaxx Sàrl in Geneva, **Switzerland**, founded **2013** under identifier `CHE-156.998.079`; this is third-party legal-entity information. [AppBrain](https://www.appbrain.com/appstore/lanscan/ios-472226235) dates the LanScan Store product to **2011**, earlier than the current legal entity's stated founding year. The app's scan-themed icon shown by Apple is a visual aid, not package-authentication evidence.

## Analyst notes

An authorized inventory sweep can resemble reconnaissance. Review scan start time, user, targeted CIDRs, TCP port list, frequency, device ownership, and whether exports leave the endpoint. A single ARP or mDNS packet is not enough to attribute a scan to LanScan.

## TPRM intake considerations

**Potential risk.** Device inventory and port results expose network topology and potentially sensitive device names. Unbounded or external-range scans may trigger monitoring, violate acceptable-use rules, or affect fragile devices.

**Questions and evidence to request.** Define allowed subnets, scan cadence, port-scan permissions, export retention, local and iCloud synchronization settings, license edition, endpoint signing and update process, data handling, incident response, and offboarding. Confirm whether external scanning and CSV sharing are restricted.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:38:52Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific, dated security or malware research story about the official LanScan Mac app was verified in the past six months.

## Sources

- [Apple exact Mac App Store listing and capabilities](https://apps.apple.com/us/app/lanscan/id472226235) (Third party; reviewed 2026-12-28 UTC)
- [Apple lookup with bundle ID and seller](https://itunes.apple.com/lookup?id=472226235&country=us) (Third party; exact Mac item; reviewed 2026-12-28 UTC)
- [Inspected LanScan bundle Info.plist](https://develop.doesitarm.com/app/lanscan/) (Third party; v6.5.8 endpoint observation; reviewed 2026-12-28 UTC)
- [iwaxx product and company description](https://www.iwaxx.com/lanscan/) (First party; reviewed 2026-12-28 UTC)
- [Vendor network discovery protocol guide](https://docs.debookee.com/en/latest/lanscan.html) (First party; protocol scope; reviewed 2026-12-28 UTC)
- [Swiss legal-entity registry aggregation](https://ranq.ch/fr/entreprises/iwaxx-sarl) (Third party; 2013 and Switzerland company scope; reviewed 2026-12-28 UTC)
- [Historical Store availability for LanScan](https://www.appbrain.com/appstore/lanscan/ios-472226235) (Third party; product launch scope; reviewed 2026-12-28 UTC)
