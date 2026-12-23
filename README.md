# Synology DSM Login Redesign Skill

Give your Synology NAS a login screen that feels like yours. With this skill, your AI agent turns your ideas into a personalized DSM welcome page. Choose your own background, colors, logo, browser-tab icon and layout while keeping Synology’s original sign-in and two-factor authentication intact.

## What the skill does

1. Asks the owner for a visual brief: background or image prompt, colors, logo/title, typography, layout, animation, mobile preferences and whether to keep or personalize the browser-tab favicon.
2. Checks DSM version and recommends the built-in Login Portal options first.
3. If a custom theme is necessary, prepares a non-functional visual preview, adapts only the presentation of the existing native login, and tests the result before installation.
4. Preserves native authentication, MFA, recovery, error messages, keyboard navigation and login/session handling.
5. Documents the exact compatibility checks, backup, rollback and testing process.

No one-size-fits-all patch. The agent designs a new theme from the user's assets, independently checks the target DSM release, and requires owner approval for production changes.

## Install / invoke

Clone or download this repository, then place the entire `synology-dsm-login-redesign-skill` directory in the coding assistant's skill directory (for Codex, `$CODEX_HOME/skills`, or `~/.codex/skills` if unset). Keep references and scripts with `SKILL.md`. Alternatively, ask the assistant to read `SKILL.md` from the checkout.

Example:

> Use synology-dsm-login-redesign-skill to personalize my own DSM login. Ask me about my preferred visual style first, make a desktop and mobile preview, and keep the original Synology authentication.

## Contents

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Agent workflow and safety boundaries |
| [Design brief](references/DESIGN-BRIEF.md) | Questions and design direction |
| [DSM compatibility and deployment](references/DSM-WORKFLOW.md) | Native settings, DOM discovery, compatibility, staging and rollback |
| [Custom browser icon (favicon)](references/FAVICON.md) | Owner-selected icon, supported discovery, size variants, backup and rollback |
| [Validation checklist](references/QA-CHECKLIST.md) | Visual and native-auth regression tests |
| [Offline verification tool](scripts/verify_candidate.py) | Compare stock and candidate bytes, gzip correspondence, manifests; no deployment |
| [AGENTS.md](AGENTS.md) | Maintainer guidance |

Start with Synology's supported [DSM Login Portal settings](https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/system_login_portal_dsm?version=7). Advanced changes to system assets are unofficial, version-specific and can be overwritten by DSM updates. They may affect vendor support and must be treated as production changes with an independent recovery route.

## Русское описание

Универсальный навык для разработки собственного оформления **штатного** входа Synology DSM. Он сначала запрашивает пожелания пользователя, затем подбирает вариант, делает визуальный предпросмотр, проверяет версию DSM, сохраняет оригиналы и тестирует результат. Агент также спросит, какую иконку вкладки браузера вы хотите: оставить штатную, использовать свою или создать новую по вашим пожеланиям. Ни одна конкретная тема, картинка или информация о чьём-либо NAS не включена.

Никаких копий формы авторизации, отправки паролей, обхода 2FA или изменения механизмов безопасности. Изменения на NAS только с разрешения владельца.