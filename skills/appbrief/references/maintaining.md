---
category: documentation
title: Maintaining AppBrief
---

# Maintaining AppBrief

Use this workflow only when the user asks for a catalog or site change. Read the checkout's `AGENTS.md`, `README.md`, and relevant `docs/` pages first. If there is no checkout, obtain the repository through an authorized GitHub tool or checkout before editing. Local file changes alone do not publish the live site.

## Research and authoring

1. Identify the exact product, publisher, package variant, access mode, and OS scope. `python3 scripts/research_queue.py --limit 50` lists chart research without network access or writes. Use `python3 scripts/new_app.py --domain example.com --category <category>` (or its `--name`, `--website`, and `--web` options) for an unpublished draft.
2. Record source URLs and first-party/third-party provenance for claims. Source process names, paths, network destinations, supported OS, and signer observations for the **specific product and OS**. Preserve contextual indicators with `detect: false`; do not infer a native client from a web service, a chart position, or a similarly named package. Use `not-established` where evidence is missing.
3. Complete Markdown in `apps/<category>/<slug>.md` with `category`, `updated`, and exact `updated_utc` (matching UTC date), business intelligence, endpoint footprint by OS, TPRM considerations, and scoped recent research. Maintain `data/publisher_facts.yml`, `data/signing_review.yml`, `data/cpe_review.yml`, and CPE/CVE evidence in `data/vulnerabilities.yml` or `data/vulnerabilities/<slug>.yml` as appropriate. Run `scripts/sync_vulnerabilities.py` after changing that evidence. The generator derives detections from reviewed indicators; do not hand-edit `generated/`.
4. Complete a chart OS only with exact store identity and matching sourced endpoint process/path evidence in `data/chart_research.yml`. Use `data/chart_brief_identity.yml` when identity is established but endpoint coverage remains in progress. `data/chart_product_groups.yml` and `data/brief_product_groups.yml` require verified product relationships. Keep one homepage card per verified identity while preserving OS-specific evidence.

## Publication gate

For **each new detection batch**, fetch Microsoft's current [Defender XDR advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables). That schema and its table pages govern Defender KQL fields; a public example-query repository is not the schema. From the repository root:

```bash
scripts/setup_local_validators.sh              # only if project-local tools are missing
.venv/bin/python scripts/schema_check.py       # live Microsoft Learn check for this batch
.venv/bin/python scripts/catalog.py generate
scripts/validate_local.sh                      # lint, Kusto parse, Sigma, LogScale checks
.venv/bin/python scripts/catalog.py build
```

The offline schema fixture is a smoke test only and cannot gate publication. Check generated diffs and source scope before committing or publishing. The GitHub Actions validation job must pass before Pages deploys. If validation cannot run, report the missing gate rather than treating a partial check as publishable. A successful parser check does not replace live tenant testing of KQL or custom LogScale field mappings.

The repository's current code supports sourced macOS/Linux endpoint process evidence; do not impose a Windows-only prerequisite from older prose. A declared OS without verified process/path coverage must show its research gap and must not generate a speculative OS-specific detection.
