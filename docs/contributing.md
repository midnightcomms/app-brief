---
category: documentation
title: Contributing application briefs
---

# Contributing application briefs

Start with a product name or base domain using `scripts/new_app.py`. A draft is deliberately unpublished. Confirm product identity and category, then document capabilities, supported operating systems, Windows paths and binaries, endpoint network destinations, signing evidence, publisher, and current brand/icon source. Prefer vendor documentation and Microsoft references. Add each OS to `supported_os` with a name, precise product or agent scope, and a vendor support URL. Distinguish desktop agents from mobile MDM, mobile backup apps, and agentless integrations. Add a source URL to every indicator. Mark contextual or optional indicators `detect: false`. Record verified certificate files under `indicators.certificates` with subject, issuer, serial, SHA-256 fingerprint, expiry, and source; use an empty list if no reliable certificate evidence exists.

Move a complete draft to `apps/<slug>.md`, add `summary`, `vendor`, and `updated` front matter, then regenerate detections. Do not edit `generated/` by hand: the linter compares every file to the profile-derived output. Run the commands in the README before opening a pull request. The live schema check is required for each batch, including a batch of one.

Add a `TPRM intake considerations` section covering endpoint and data access, privilege and remote control risk, security controls to verify, privacy and subprocessors, resilience, incident notification, and offboarding. Separate vendor-published facts from questions that require an intake response. Review detection precision, expected administration, regional endpoints, installation variants, and certificate rotation. State uncertainty in the brief. Do not claim that the initial five products are the top five by market share; the cohort comes from a published G2 list.
