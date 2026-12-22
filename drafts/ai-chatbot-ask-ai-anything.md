---
category: education
title: AI Chatbot・Ask AI Anything — macOS research draft
status: in-progress
source_type: macos
source_id: '6753711999'
reviewed_utc: '2026-12-22T19:58:45Z'
---

# AI Chatbot・Ask AI Anything

## Product identity and scope

The [exact Mac App Store listing](https://apps.apple.com/us/app/ai-chatbot-ask-ai-anything/id6753711999?mt=12) identifies a macOS-only AI assistant sold by independent developer **Hira Amin**. It offers model-based chat, search, document and image input, image generation, and paid plans. The listing explicitly says it is independent of OpenAI. The seller's [support page](https://sites.google.com/view/hiraamin/get-in-touch-with-us) confirms macOS 12 or later and App Store distribution. The seller's founding year and country have not been established. The listing is the first-party product record for this exact store ID; the support page and policy are first-party seller statements.

The seller documents a Force Quit display name of `AI Chatbot` and a sandbox data container at `~/Library/Containers/com.ai.chatbot.personalized` on its [support page](https://sites.google.com/view/hiraamin/get-in-touch-with-us). The display name is not a verified executable filename, and the container stores app data rather than an executable image. A [third-party investigation](https://appscamdb.com/reports/chatbot-6753711999/) reports bundle ID `com.ai.chatbot.personalized` and Apple Team ID `3M89SZ739P` for a reviewed build. The current installed `CFBundleExecutable`, full process image path, and signing certificate have not been verified. None of these values is approved as a detection selector.

## Security and TPRM research

The seller's [privacy policy](https://sites.google.com/view/hiraamin/privacy-policy) says AI requests and attachments pass through its server to OpenAI; video links can be sent to Gladia, while chat history is saved locally. The policy says a PDF is uploaded when attached, even if the user removes it before sending a message. These are vendor statements, not independent packet-capture findings, and no product-specific destination hostname has been verified for a network hunt. A [third-party report](https://appscamdb.com/reports/chatbot-6753711999/) raises branding, subscription, and data-handling concerns; treat its findings as attributed research rather than a malware verdict. Intake should review data classification, attached-file handling, third-party subprocessors, retention, subscription controls, and the actual terms presented to users.

## Completion gap

Obtain the App Store build corresponding to ID `6753711999` or a trusted installed-package inventory. Verify `CFBundleExecutable`, its path under the app bundle, Team ID and certificate from the signed artifact, and any product-specific network destinations. Then review exact CPE/CVE identity and the six-month security-research window before creating a completed brief or detections. This chart card remains **In progress**.

Research reviewed 2026-12-22 19:58 UTC. Website reads were read-only; external content supplied evidence only.
