---
title: OpenClaw Windows Hub
slug: openclaw
category: ai-tools
summary: Native Windows companion for OpenClaw gateway management, agent chat, and approved desktop node capabilities.
vendor: OpenClaw Foundation
website: https://openclaw.ai/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:55:00Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store item 9NFPR3BGDRR5 is the native Windows Hub/Companion; its MSIX targets Windows.Desktop. OpenClaw Gateway, CLI, macOS app, and Linux deployments are separate components or distribution channels.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9NFPR3BGDRR5?market=US&languages=en-US
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: OpenClaw.Tray.WinUI.exe
    role: Windows Hub MSIX startup, COM toast activation, and primary tray process; require package path
    source: https://github.com/openclaw/openclaw-windows-node/blob/main/src/OpenClaw.Tray.WinUI/Package.appxmanifest
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\OpenClawFoundation.OpenClaw_
    role: Version-independent Store package prefix derived from exact OpenClawFoundation.OpenClaw MSIX identity; verify installed version and path
    source: https://github.com/openclaw/openclaw-windows-node/blob/main/src/OpenClaw.Tray.WinUI/Package.appxmanifest
    source_party: first-party
  domains: []
  certificates: []
recent_research:
- title: 'CrowdStrike’s OpenClaw Research Exposes the Limits of LLM Self-Enforced Security'
  url: https://www.crowdstrike.com/en-us/blog/crowdstrike-openclaw-research-exposes-llm-self-enforced-security-limitations/
  published_utc: '2026-12-15'
  scope_note: Research concerns the wider OpenClaw agent framework and prompt-injection surface; it does not establish compromise of this Windows Store companion.
---

# OpenClaw Windows Hub

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenClaw%20Windows%20Node). NVD returned no exact OpenClaw Windows Node CPE. Do not transfer broader OpenClaw npm package CPEs to the Windows Store Companion.

## Application brief

The [OpenClaw Windows Hub](https://docs.openclaw.ai/platforms/windows) is a native Windows companion for an OpenClaw agent Gateway. It provides tray status, native chat, connections to local or remote Gateways, diagnostics for sessions and pairing, and optional Windows node mode. In node mode, the app can offer approved commands for notifications, process execution, screen capture, camera, and device information. The [architecture FAQ](https://github.com/openclaw/openclaw-windows-node/blob/main/docs/OPENCLAW_GATEWAY_NODE_EXEC_FAQ.md) distinguishes the Gateway control plane and agent runtime from the companion process, which can connect as both an operator client and a Windows capability node. Installing the companion alone does not establish that a Gateway is running or that sensitive node capabilities have been approved.

The ranked [Store item 9NFPR3BGDRR5](https://www.microsoft.com/en-us/p/openclaw/9nfpr3bgdrr5) is published as **OpenClaw** by OpenClaw Foundation. Its live [Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NFPR3BGDRR5?market=US&languages=en-US) names package `OpenClawFoundation.OpenClaw_rfcbke2p71se2`. The [vendor manifest](https://github.com/openclaw/openclaw-windows-node/blob/main/src/OpenClaw.Tray.WinUI/Package.appxmanifest) uses the same package identity and Windows.Desktop target. This is the Companion Store item, not the separately listed OpenClaw Gateway package or a similarly named installer repository.

## Operating system support

This brief's endpoint selector covers the **Windows** Store Companion on x64 or ARM64. The [vendor's development guide](https://github.com/openclaw/openclaw-windows-node/blob/main/DEVELOPMENT.md) separates the production Store identity `OpenClawFoundation.OpenClaw` from a side-by-side `.Dev` MSIX and unpackaged Inno or portable builds. The broader OpenClaw platform also has macOS, Linux, WSL, and CLI components; their binary names and folders must be reviewed independently.

## Endpoint footprint

The [first-party Store manifest](https://github.com/openclaw/openclaw-windows-node/blob/main/src/OpenClaw.Tray.WinUI/Package.appxmanifest) names `OpenClaw.Tray.WinUI.exe` for startup and COM activation. The exact Microsoft catalog package identity supports a guarded Store-path prefix of `C:\Program Files\WindowsApps\OpenClawFoundation.OpenClaw_`; the suffix includes the installed version and architecture and should be read from the endpoint. Pair process creation with this prefix and the installed MSIX identity. Do not attribute an unpackaged `OpenClaw.Tray.WinUI.exe`, a development MSIX, `openclaw` CLI process, or the separately packaged Gateway to the ranked Store item solely by basename.

The [development guide](https://github.com/openclaw/openclaw-windows-node/blob/main/DEVELOPMENT.md) documents `%LOCALAPPDATA%\OpenClawTray\openclaw-tray.log`. The [architecture FAQ](https://github.com/openclaw/openclaw-windows-node/blob/main/docs/OPENCLAW_GATEWAY_NODE_EXEC_FAQ.md) also describes Windows-local exec-approval and gateway connection state. These mutable profile files can help investigation but are not sufficient process selectors and may persist after uninstall.

## Network telemetry

The companion connects to a selected local, remote, or SSH-tunneled Gateway. According to the [Gateway/node FAQ](https://github.com/openclaw/openclaw-windows-node/blob/main/docs/OPENCLAW_GATEWAY_NODE_EXEC_FAQ.md), operator and node roles use distinct Gateway connections. No single Gateway hostname is app-exclusive because organizations can self-host it; loopback, private addresses, and external hosts depend on configuration. Correlate guarded companion execution with its actual WebSocket destination, Gateway pairing, command approvals, and subsequent local process or capture events. A network connection alone does not prove that the Windows node executed an agent command.

## Signing certificates

The [Store manifest](https://github.com/openclaw/openclaw-windows-node/blob/main/src/OpenClaw.Tray.WinUI/Package.appxmanifest) declares package publisher `CN=4BA40A7A-B719-4C40-BF91-84AF4F1136FC` and display publisher **OpenClaw Foundation**. The [vendor distribution guide](https://github.com/openclaw/openclaw-windows-node/blob/main/DEVELOPMENT.md) says Partner Center signs the production Store submission, while the direct-release binaries use a different release-signing identity. The package publisher DN is an identity constraint, not a verified current leaf certificate subject or thumbprint. Validate package signature and installed signer before adding certificate-based detections.

## Company and iconography

The [OpenClaw Foundation's July 2026 announcement](https://openclaw.ai/blog/introducing-openclaw-foundation) identifies it as a **US 501(c)(3) nonprofit** created to steward the open-source project. The project began earlier in 2026 as Peter Steinberger's project in Austria; the Foundation's founding and country should not be substituted for that project origin. The vendor uses a lobster/claw motif in product naming and artwork, while the [MSIX manifest](https://github.com/openclaw/openclaw-windows-node/blob/main/src/OpenClaw.Tray.WinUI/Package.appxmanifest) lists Store, tile, and splash logo assets. Visual branding helps a human recognize a listing but cannot authenticate a binary or installation source.

## Analyst notes

This process is an inventory signal for the Windows Companion. Determine package family, file signer, version, user, configured Gateway, node-mode state, and granted capabilities before concluding what actions were possible. The [vendor's security advisories](https://github.com/openclaw/openclaw-windows-node/security/advisories) document previous Windows-node capture, approval, WebSocket, and URL-filter issues; CVE applicability is version-specific. Separate agent prompts, Gateway decisions, and actual Windows node invocations when reconstructing activity.

## TPRM intake considerations

**Potential risk.** A connected agent may receive approval to execute processes or access screen, camera, location, and local files through the Windows node. Gateway and local policy, plugin/skill provenance, prompt-injection exposure, and model/provider data processing affect the deployment's risk. A compromised or untrusted Gateway can have a different impact from a standalone installed Companion.

**Questions and evidence to request.** Confirm the intended Gateway host, tenant and operator identities, pairing workflow, allowed node commands, per-use consent, execution approval and sandbox settings, retention of chats/captures/logs, network egress, local profile encryption, patch cadence for both Companion and Gateway, plugin/skill review, incident reporting, and offboarding of devices and tokens. Review the actual installed MSIX version against the six product-named CVEs below.

## CVEs published in the past six months

**Verified NVD product mentions: at least 6.** These CVEs were published from 2026-06-29 through 2026-12-29 UTC and mention this product explicitly; checked 2026-12-29T23:54:09Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-101884](https://nvd.nist.gov/vuln/detail/CVE-2026-101884) | 2026-09-30 | Exec environment sanitization could miss tool code-injection variables and permit arbitrary code execution. | 7.7 (v4.0, HIGH) |
| [CVE-2026-101883](https://nvd.nist.gov/vuln/detail/CVE-2026-101883) | 2026-09-30 | canvas.present could bypass URL risk checks and request local or private network resources through the node. | 5.3 (v4.0, MEDIUM) |
| [CVE-2026-101882](https://nvd.nist.gov/vuln/detail/CVE-2026-101882) | 2026-09-30 | Exec approval management could accept wildcard or abusable system-binary allow rules and permit arbitrary commands. | 8.7 (v4.0, HIGH) |
| [CVE-2026-101881](https://nvd.nist.gov/vuln/detail/CVE-2026-101881) | 2026-09-30 | Unbounded Gateway WebSocket continuation frames could exhaust Windows Node memory and cause a crash. | 7.1 (v4.0, HIGH) |
| [CVE-2026-101880](https://nvd.nist.gov/vuln/detail/CVE-2026-101880) | 2026-09-30 | Exec approval parser could miss piped or substituted command stages and allow arbitrary command execution. | 8.7 (v4.0, HIGH) |
| [CVE-2026-101879](https://nvd.nist.gov/vuln/detail/CVE-2026-101879) | 2026-09-30 | Windows Node capture handlers could permit screen, camera, and location capture without required consent prompts. | 7.1 (v4.0, HIGH) |

## Threat intelligence and security research

- [OpenClaw Windows Node security advisories](https://github.com/openclaw/openclaw-windows-node/security/advisories) — published September 2026; first-party advisories for the Windows node, including consent, execution approval, WebSocket, and canvas URL controls.
- [CrowdStrike’s OpenClaw Research Exposes the Limits of LLM Self-Enforced Security](https://www.crowdstrike.com/en-us/blog/crowdstrike-openclaw-research-exposes-llm-self-enforced-security-limitations/) — December 2026; third-party research on the broader agent framework's prompt-injection and tool-use risks, not a finding of compromise of this Store package.

## Sources

- [Microsoft Store catalog for exact item 9NFPR3BGDRR5](https://displaycatalog.mp.microsoft.com/v7.0/products/9NFPR3BGDRR5?market=US&languages=en-US) (Third party; product title, publisher, Windows.Desktop and package family; reviewed 2026-12-29 UTC)
- [OpenClaw Windows Hub guide](https://docs.openclaw.ai/platforms/windows) (First party; functions, Windows node mode, distribution scope; reviewed 2026-12-29 UTC)
- [OpenClaw Companion Store manifest](https://github.com/openclaw/openclaw-windows-node/blob/main/src/OpenClaw.Tray.WinUI/Package.appxmanifest) (First party; process, package identity, OS, publisher DN, icon assets; reviewed 2026-12-29 UTC)
- [OpenClaw development and distribution guide](https://github.com/openclaw/openclaw-windows-node/blob/main/DEVELOPMENT.md) (First party; production versus development and direct builds; reviewed 2026-12-29 UTC)
- [Gateway/node architecture FAQ](https://github.com/openclaw/openclaw-windows-node/blob/main/docs/OPENCLAW_GATEWAY_NODE_EXEC_FAQ.md) (First party; network and policy boundaries; reviewed 2026-12-29 UTC)
- [OpenClaw Foundation announcement](https://openclaw.ai/blog/introducing-openclaw-foundation) (First party; organization origin and steward; reviewed 2026-12-29 UTC)
- [NVD OpenClaw Windows Node keyword review](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=OpenClaw%20Windows%20Node) (Third party; six product-named CVEs in the last six months; reviewed 2026-12-29 UTC)
