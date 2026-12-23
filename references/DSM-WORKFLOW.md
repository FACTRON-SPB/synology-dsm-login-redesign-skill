# DSM workflow, version compatibility and recovery

## Supported first

Consult [Synology Knowledge Center – DSM Login Portal](https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/system_login_portal_dsm?version=7) for the installed version. DSM 7 documents a Login Style editor under Control Panel → Login Portal → DSM; available templates, title, background, logo and welcome copy may be enough. DSM and application-specific login portals have distinct settings. Do not change HTTP/HTTPS ports, reverse proxy, authentication, certificates, MFA or network access for a styling task.

If supported settings meet the brief, use them and document how to restore the previous settings. Stop there. Treat advanced modifications as unsupported, explicitly authorized local administration, not an official API.

## Advanced presentation override

- First inspect the installed DSM version/build, native DOM and resources used by the login route. Do not assume CSS selectors or paths remain stable. On some DSM 7.2 installations, the login distribution includes `style.css` / `style.css.gz` and `dsm.login.bundle.js` / `dsm.login.bundle.js.gz` beneath `/usr/syno/synoman/webman/login/dist/`. This is an observed layout, not a universal contract. Discover exact live resources rather than blindly using these paths.
- Maintain access through an independently authenticated admin session and an authorized recovery route. Do not expose SSH or other services just to apply a theme. Preserve independently verified host identity.
- Use only a presentation layer and preserve native DOM controls, their semantics and handlers. Avoid adding JavaScript unless necessary for a decorative UI interaction; never modify native JS logic, handle credentials or send requests. The genuine authentication panel must remain usable; if styling is missing or fails, leave it visible. Use scoped CSS to avoid changing applications or security prompts.
- Frameworks may overwrite classes on managed wrappers when entering the loading/disabled state. A theme dependent on a wrapper's injected class may vanish during transition. Inspect the actual rendered state and use a stable, strictly scoped marker or native state that survives remounts, with safe fallback. Test repetitive toggles (if there is a disclosure), disabled/loading state and reduced motion.
- Default to CSS for secondary control styling. A visually redesigned checkbox must retain its actual native input, checked state, accessible name and keyboard behavior. Back navigation should use its existing button. Hide only explicitly identified decorative text; never suppress errors, security warnings, recovery or alternate-auth options.

## Backup and candidate

Before an authorized change, store a restricted verified snapshot of every affected stock and existing live file outside the web root, including compressed companions. Record SHA-256, owner/group/mode and DSM build. Keep pristine backups separate from earlier-theme snapshots. Do not export them into public repos. Never patch an already modified base by appending another complete theme; use a verified stock base matching the installed build. Prepare candidate offline from exact local vendor bytes, with original bytes unchanged; install only the scoped presentation change. The included validator checks byte-prefix and gzip-pair invariants on local copies. It is not a patch installer and does not verify semantics.

Validate the appearance and native controls in a disposable browser before committing any server-side changes. For approved rollout, recheck current hashes and metadata immediately before installing. Preserve owner/group/mode, use atomic per-file replacement of verified staged assets, and keep compressed and uncompressed bytes consistent. Restore all affected files if any step fails; avoid service restarts and unrelated configuration changes. Force reload/check the actual served assets in a clean browser.

## Optional browser favicon

For icon-only changes, follow [Favicon workflow](FAVICON.md). Do not modify the login bundles solely to change tab graphics. On a given build there may be multiple favicon resources and shared icons for shortcuts or the desktop. Inspect the live markup and confirm scope with the owner first.

## Rollback and upgrade

If the user cannot sign in, stock appearance flashes unexpectedly, an auth option disappears, errors are unreadable, or checks fail: restore all affected files from the verified known-good snapshot for that exact build using the independent admin route. Verify hashes, metadata, decompressed bytes, and native login. Leave the existing authenticated recovery session open until the owner confirms success.

DSM updates may modify or replace files. Do not automatically reapply an old patch to a new build. Reinspect actual DOM/resources, hash stock files, rebuild and validate with owner approval. Do not promise vendor support for an advanced override.
