---
title: Mremote
slug: mremote
vendor: EGSCI SARL
website: https://egs.ci/mremote.html
summary: Ivorian remote support and endpoint management agent with desktop, file, shell and service actions.
category: rmm
supported_os:
- name: Windows
  scope: Vendor Mremote remote support and inspected Windows agent.
  source: https://egs.ci/mremote.html
  source_party: first-party
indicators:
  binaries:
  - value: mremote-agent.exe
    role: Product-named Windows agent binary in inspected sample.
    source: https://lolrmm.io/tools/mremote/
    source_party: third-party
  paths:
  - value: C:\Users\
    role: Per-user Mremote agent is below AppData Roaming; exact username varies, so this parent path
      is context only.
    source: https://lolrmm.io/tools/mremote/
    source_party: third-party
    detect: false
  - value: C:\ProgramData\Mremote\
    role: Service-mode deployment root with variable deployment ID; context only.
    source: https://lolrmm.io/tools/mremote/
    source_party: third-party
    detect: false
  domains:
  - value: api.mremote.io
    role: WebSocket relay embedded in inspected agent; verify tenant context.
    source: https://lolrmm.io/tools/mremote/
    source_party: third-party
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Mremote

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=mremote). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Mremote is EGSCI’s remote PC maintenance product for support businesses. The Windows agent provides remote display and input, files, chat, clipboard, consent-gated camera/microphone access, shell and PowerShell commands, and optional persistent service mode. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

LOLRMM static analysis identified `mremote-agent.exe` as the distributed product binary; installed user-mode agent files land below `%APPDATA%\Mremote\agent.exe`, `agent.log` and `enrolled.json`. The exact `C:\Users\<username>` segment varies, so no broad `agent.exe` rule or fabricated absolute path is emitted. Service mode may use `%ProgramData%\Mremote\<deployment-id>` and default service `MremoteAgent` or a deployment-specific name.

## Operating system support

Windows: Vendor Mremote remote support and inspected Windows agent.

## Network telemetry

The inspected binary embeds `api.mremote.io` as a WebSocket relay on TLS port 443. Compare this host and the Mremote console with the contracted EGSCI deployment; a bare DNS observation is insufficient for endpoint presence.

## Signing certificates

A universal Windows signer was not established for the reviewed sample. Product metadata and filename do not prove Authenticode trust; check the local file and tenant registration.

## Company and iconography

EGSCI SARL says it was founded in Abidjan, Côte d’Ivoire in 2018. Its official Mremote page uses a blue desktop/monitor icon and shows remote-support UI artwork. This product is unrelated to the older mRemoteNG connection manager.

## Analyst notes

LOLRMM noted a configured agent delivered under an Adobe-themed name through a third-party chain, but did not attribute that distribution to the publisher. Verify installer origin, deployment ID, user consent and commands before interpreting the event.

## TPRM intake considerations

Request legal entity and regional hosting, technician MFA/RBAC, consent mode, file and shell controls, camera/mic authorization, session recording, service persistence, logs and retention, update signing, incident response and offboarding.

**Intake evidence requests**

- Which EGSCI deployment ID and service mode are authorized for each PC?
- Show user consent for camera/mic, remote shell and file actions plus technician MFA.
- Provide relay location, session logs and data retention terms.
- How are per-user enrollment files and service-mode registrations revoked?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [EGSCI Mremote product](https://egs.ci/mremote.html) (First Party)
- [EGSCI company](https://egs.ci/a-propos.html) (First Party)
- [LOLRMM Mremote static research](https://lolrmm.io/tools/mremote/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
