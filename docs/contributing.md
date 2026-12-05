---
category: documentation
title: Contributing application briefs
---

# Contributing application briefs

Start with a product name or base domain using `scripts/new_app.py`. A draft is deliberately unpublished. Confirm product identity and category, then document capabilities, supported operating systems, Windows paths and binaries, endpoint network destinations, signing evidence, publisher, and current brand/icon source. Prefer vendor documentation and Microsoft references. Add each OS to `supported_os` with a name, precise product or agent scope, and a vendor support URL. Distinguish desktop agents from mobile MDM, mobile backup apps, and agentless integrations. Add a source URL to every indicator. Mark contextual or optional indicators `detect: false`. Record verified certificate files under `indicators.certificates` with subject, issuer, serial, SHA-256 fingerprint, expiry, and source; use an empty list if no reliable certificate evidence exists.

Move a complete draft to `apps/<category>/<slug>.md`, add `summary` and `vendor` front matter, and update `updated` and `updated_utc` when the brief is reviewed. The latter must be an exact UTC timestamp such as `2026-12-05T20:00:00Z`, with the same UTC date as `updated`. Then regenerate detections. Do not edit `generated/` by hand: the linter compares every file to the profile-derived output. Run the commands in the README before opening a pull request. The live schema check is required for each batch, including a batch of one.

For a browser-only service, set `presence_mode: web`, use an exact vendor-supported entry hostname under `indicators.domains`, and leave binaries and paths empty. State the access platform precisely. The generator produces a Defender network-host hunt and a Sigma DNS rule. Do not put a shared browser process, PWA shell, or installer filename in the product's process list without separate evidence of a native executable. A web-entry hostname is a presence lead, not a complete network allowlist or proof of authenticated use.

Add a `TPRM intake considerations` section covering endpoint and data access, privilege and remote control risk, security controls to verify, privacy and subprocessors, resilience, incident notification, and offboarding. Separate vendor-published facts from questions that require an intake response. Review detection precision, expected administration, regional endpoints, installation variants, and certificate rotation. State uncertainty in the brief. Describe the 50-application cohort as an editorial selection of widely used workplace software, not as a measured popularity ranking.
