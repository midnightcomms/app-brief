---
title: Resonance
slug: resonance-api-client
category: developer-tools
summary: Local-first desktop API client for REST, GraphQL, gRPC, WebSocket, SSE, and MQTT testing.
vendor: db-mobile / Dennis Blümer
website: https://db-mobile.github.io/resonance/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Exact ranked Flathub io.github.db_mobile.resonance package and Tauri executable.
  source: https://raw.githubusercontent.com/flathub/io.github.db_mobile.resonance/master/io.github.db_mobile.resonance.yml
  source_party: third-party
- name: macOS
  scope: Publisher offers DMG/Homebrew builds; the Linux Flatpak path does not apply.
  source: https://github.com/db-mobile/resonance
  source_party: first-party
- name: Windows
  scope: Publisher offers a Windows installer/winget package; the Linux Flatpak path does not apply.
  source: https://github.com/db-mobile/resonance
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: resonance
      role: Exact Flathub Tauri app and command-line image installed from source
      source: https://raw.githubusercontent.com/flathub/io.github.db_mobile.resonance/master/io.github.db_mobile.resonance.yml
      source_party: third-party
    paths:
    - value: /app/bin/resonance
      role: Flatpak internal executable installed by the build manifest
      source: https://raw.githubusercontent.com/flathub/io.github.db_mobile.resonance/master/io.github.db_mobile.resonance.yml
      source_party: third-party
recent_research: []
---

# Resonance

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Resonance%20db-mobile). Exact CPE for db-mobile Resonance API client Flatpak not verified; similarly named music players excluded.

## Application brief

[Resonance](https://github.com/db-mobile/resonance) is a local-first developer API client. It builds and runs REST, GraphQL, gRPC, WebSocket, SSE, and MQTT requests; imports OpenAPI, Postman, Insomnia, HAR, and cURL collections; supports variables, scripts, mock servers, and a collection runner. The publisher says collections live as local YAML files without an account or cloud synchronization and secrets use the OS keychain. The exact ranked Linux product is [Flathub `io.github.db_mobile.resonance`](https://flathub.org/apps/io.github.db_mobile.resonance), whose manifest builds the publisher's Rust/Tauri project. A separately branded music application called Resonance must not be merged with this API client.

## Endpoint footprint

The [Flathub manifest](https://raw.githubusercontent.com/flathub/io.github.db_mobile.resonance/master/io.github.db_mobile.resonance.yml) declares `command: resonance`, compiles the tagged source, and explicitly installs `target/release/resonance` to `/app/bin/resonance`. This path is inside the Flatpak runtime. Correlate a Linux process with installed Flatpak ID `io.github.db_mobile.resonance` and the package commit. The publisher also distributes Windows and macOS binaries, but exact installed paths and signer names for those channels were not verified here.

## Network telemetry

The manifest permits outbound network access, and the app intentionally contacts user-configured API endpoints. Protocols include HTTP(S), gRPC, WebSocket, SSE, and MQTT; configured mock servers can expose local listeners. No fixed publisher hostname is a reliable installation indicator. Examine the process, request target, TLS identity, collection, environment variables, and user authorization. The [publisher's README](https://github.com/db-mobile/resonance) says API secrets use OS keychains and can fall back to unencrypted local storage in a Snap configuration without the password manager interface; that Snap caveat is not proof of a Flatpak defect.

## Signing certificates

The exact Flathub package is built from publisher source, but neither the [manifest](https://raw.githubusercontent.com/flathub/io.github.db_mobile.resonance/master/io.github.db_mobile.resonance.yml) nor the publisher README provides a running binary's current certificate subject or fingerprint. Verify the deployed package provenance. Windows and macOS signing require separate installed-artifact review.

## Company and iconography

[Flathub](https://flathub.org/apps/io.github.db_mobile.resonance) names **Dennis Blümer** as publisher and links to the `db-mobile` project. This is an open-source project; a legal company founding year and country of origin were not established. The Flatpak manifest installs `assets/icons/icon.svg` and a desktop file under the exact app ID; use those publisher assets for recognition, not endpoint attribution.

## Analyst notes

An API-client hit does not show which API was contacted or what data was sent. Review request histories, imported collections, scripts, environment files, OS keychain access, proxy or mTLS settings, and authorization before drawing conclusions. Distinguish the Flatpak desktop image from the separately released `resonance` headless CLI.

## TPRM intake considerations

**Potential risk.** API test collections can contain credentials, tokens, customer data, internal service URLs, and scripts. A local-first design narrows hosted-service reliance, but request traffic goes to arbitrary configured endpoints and file imports may contain sensitive material. The app can execute request scripts and mock services.

**Questions and evidence to request.** Confirm allowed environments and test data, keychain/secret storage, collection sharing and version-control policy, TLS/mTLS handling, proxy logs, script permissions, mock-server listeners, local retention and deletion, package update provenance, vulnerability response, and ownership of API credentials. Validate deployed Flatpak ID, commit, and signature before allowlisting.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:55:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or vulnerability research article in the six-month window was verified. This is a source-coverage limit, not a statement that the app is vulnerability-free.

## Sources

- [Publisher project](https://github.com/db-mobile/resonance) (First party; functions, OS support, keychain and local data)
- [Exact Flathub manifest](https://raw.githubusercontent.com/flathub/io.github.db_mobile.resonance/master/io.github.db_mobile.resonance.yml) (Third party; app ID, compiled image, path, permissions)
- [Flathub listing](https://flathub.org/apps/io.github.db_mobile.resonance) (Third party; publisher and product identity)
