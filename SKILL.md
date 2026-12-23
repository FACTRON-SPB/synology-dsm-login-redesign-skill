---
name: synology-dsm-login-redesign-skill
description: Guide an authorized Synology NAS owner through design-neutral DSM welcome/login appearance customization, from a visual brief and safe preview to native Login Portal settings or version-specific presentation changes with validation and rollback. Use for legitimate styling and recovery, never for copied login pages or authentication changes.
---

# Synology DSM login redesign

Design a theme from the owner's actual taste and assets. Keep the genuine DSM login page, origin, native form, processing, MFA, session and recovery mechanisms intact.

## Workflow

1. **Establish scope and intake.** Confirm the owner administers this NAS. Find the DSM version/build and which portal is in scope. Ask the short set of unanswered design questions in [Design brief](references/DESIGN-BRIEF.md): name/title, background artwork or prompt, accent colors, typography, density, placement, motion and browser-tab favicon. Explicitly ask whether the owner wants the default icon, their own supplied image, or a new icon designed for them; if a custom icon is selected, ask about its symbol/initials, colors and background. Skip only questions already answered. Offer a few coherent choices if the owner has no preference. Never assume a fixed theme or reuse another owner's visual assets.
2. **Choose the least invasive route.** Verify the current official [DSM Login Portal settings](https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/system_login_portal_dsm?version=7). Use supported templates, background, logo and welcome text where sufficient. Only consider advanced presentation overrides when these are inadequate and the owner explicitly agrees. Read [DSM workflow](references/DSM-WORKFLOW.md). If a custom favicon was requested, read [Favicon workflow](references/FAVICON.md) and handle it separately from the login bundles; omit any favicon changes if the owner chooses the default.
3. **Preview first.** Generate/choose approved local assets and produce a local visual-only mockup with inert, non-submitting placeholders, visibly marked preview. Never create a working copy of a login form. Show desktop/mobile and relevant interaction states. Obtain design approval before deployment.
4. **Inspect before styling.** Work against the specific DSM build and actual native rendered DOM. Scope presentation rules to identified elements; prefer CSS rather than JavaScript. No credential listeners, reading input values, form submission, network/auth proxies, session or security changes. Keep genuine login visible and identifiable, including when a decorative splash is used. Keep accessible native navigation, recovery, errors and alternative sign-in methods.
5. **Validate in isolation.** Test the proposed CSS on a disposable browser view before installing. Inspect username/password transitions, focus, back, native remember preference, MFA route, errors, safe recovery, motion and mobile behavior. Use [QA checklist](references/QA-CHECKLIST.md). Inspect system asset pairs and build hashes if advanced styling was authorized.
6. **Deploy with consent only.** Verify the owner has independent administrator recovery access. Back up stock and current assets securely outside web access; use verified local staging, preserve exact system metadata and plain/gzip coherence. A mismatch or missing backup is a stop condition. Roll back promptly if native login breaks. Never restart services or alter unrelated settings just to apply a style.
7. **Deliver.** Record design decisions, precise DSM/build compatibility, verified results, screenshots without real login information, and rollback steps. Full native login including MFA is verified by the owner; never ask for their password or code in chat. Do not copy their system files, credentials, host addresses, screenshots with identifying details, or artwork into public repositories.

## Routing

- Visual discovery, art direction, intake: [Design brief](references/DESIGN-BRIEF.md).
- Supported settings, advanced compatibility and safe recovery: [DSM workflow](references/DSM-WORKFLOW.md).
- Owner-selected browser-tab favicon: [Favicon workflow](references/FAVICON.md).
- Acceptance tests, owner-only verification and common regressions: [QA checklist](references/QA-CHECKLIST.md).
- Optional offline read-only integrity check: `python scripts/verify_candidate.py STOCK CANDIDATE`. It validates structural integrity, not the safety of a CSS design or completeness of a login flow.
