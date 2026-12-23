# Quality and regression checklist

Record real observations and mark untested items as untested.

| Check | Acceptance |
|---|---|
| Asset loading | Local/existing allowed origins only; no unnecessary calls; coherent gzip/plain if present |
| Branding | User-approved art/logo/colors, native login still clearly identifiable |
| Browser-tab icon (if requested) | Owner-approved symbol, readable at 16/32 px; all declared icon resources served with correct bytes/type/size; clean browser context confirms appearance; native login unchanged |
| Desktop/mobile | Viewports e.g. 1440×900, 1920×1080, 390×844, 320px width and short-height; no clipping/overflow |
| Inputs | Genuine native user/password/options controls retained; readable focus/placeholder and errors |
| Keyboard | Tab, enter, back, native focus indicators, reasonable touch targets |
| Native transitions | username → password, loading/disabled state, visible errors, alternate auth, recovery and 2FA route; test without recording real credentials |
| Secondary controls | Actual remember-session checked state toggles, native back behavior; no changed default |
| Motion | Short/subtle; reduced-motion support; no flashes of incompatible stock styles; no premature hidden focus |
| Full login | Owner enters their credentials and MFA on genuine DSM; confirms desktop then logout. Assistant does not collect secrets or bypass challenges |
| Recovery | Verified backup hashes, plain/gzip pair equivalence, documented recovery path, quick rollback readiness |
| Screenshots | No real usernames, passwords, codes, URLs, session identifiers or private data in shared/public images |

## Common failures

- Original stock background returns during the submit/loading transition: verify that the framework replaces class names; scope presentation using a stable marker/state and sample the transition, not just static screenshots.
- Switch looks selected but native input did not change: style the actual control and test both states; never use a decorative replacement input or change defaults.
- Back arrow misaligned or wrong action: keep native control, test keyboard/focus and mobile.
- CSS change appears only after hard refresh: compare actual served bytes, cache and compressed asset pair; avoid repeatedly appending code or restarting the whole NAS.
- Alternate native authentication or recovery disappears: reject the theme and restore known-good files immediately.
- MFA prevents end-to-end testing: distinguish verified visual/native transition checks from full owner-only login. Do not infer completion.

A visual pass is not proof of secure or successful authentication. No real credentials in screenshots, scripts, console logging, reports or public source control.
