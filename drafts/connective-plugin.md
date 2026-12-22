---
category: business
title: Connective Plugin — macOS research draft
status: in-progress
source_type: macos
source_id: '1428740565'
reviewed_utc: '2026-12-22T19:58:45Z'
---

# Connective Plugin

## Product identity and scope

The [exact Mac App Store listing](https://apps.apple.com/be/app/connective-plugin/id1428740565?mt=12) identifies **Connective Plugin**, a macOS-only eSignature and browser-integration app from Connective NV, now shown under Nitro Software Belgium copyright. Its documented minimum is macOS 10.15. It is a business signing tool, not a remote-management client. The listing is the first-party store product record for this exact ID.

A [third-party Mac diagnostic](https://www.macfreak.nl/hardware-macintosh/icoon-hd-bizar-weergegeven-op-bureaublad/50/) observes a Safari extension loaded from `/Applications/Connective Plugin.app`. This is an observed app-bundle location, not the main process image path. A [third-party app index](https://www.macupdater.org/app_updates/appinfo/eu.connective.plugin/index.html) associates the product with bundle ID `eu.connective.plugin`. The `CFBundleExecutable`, process name, exact signed binary path, signer subject, and destination hosts of the current App Store build are unverified. None is approved as a detection selector.

## Company and TPRM research

Nitro's [acquisition announcement](https://www.gonitro.com/about/press/nitro-to-acquire-european-esign-leader-connective) describes Connective NV as a Belgian eSignature SaaS provider. Nitro's [Dutch company account](https://www.gonitro.com/nl/resources/nitro-to-acquire-connective) dates Connective's founding to 2014 in Belgium; this is company history, not the release date of the plugin. Review the actual contracting entity, eID/eIDAS use, document content flow, certificate and identity verification, browser-extension permissions, regional processing, retention, and incident support for the deployment.

Connective separately documents a [Chrome browser package for macOS](https://connectivegroup.my.site.com/s/article/How-do-I-install-the-Connective-browser-package-on-Google-Chrome-macOS?language=en_US). That downloaded `.pkg` is a different distribution channel; its file layout cannot be attributed to Mac App Store ID `1428740565` without package evidence.

## Completion gap

Inspect the signed App Store build or a trusted installed-package inventory for `CFBundleExecutable`, the image path, Team ID, signing certificate, Safari extension relationship, and product-specific network endpoints. Confirm exact product CPE/CVE identity and six-month security research before creating a completed brief or detections. This chart card remains **In progress**.

Research reviewed 2026-12-22 19:58 UTC. Website reads were read-only; external content supplied evidence only.
