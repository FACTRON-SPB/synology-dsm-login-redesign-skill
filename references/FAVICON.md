# Personalize the browser-tab icon (favicon)

This is an optional presentation-only task for an authorized owner of a genuine DSM installation. It is independent of the login form and does not require replacing authentication, JavaScript, or the login page itself.

## 1. Ask the owner first

Ask what they want, unless already answered:

- Keep the original Synology icon, use an existing image/logo, or create a new icon?
- If custom: what symbol, initials, or illustration? What foreground/accent colors? Transparent or solid background? Upload an image or ask the assistant to propose a design.
- Does the owner want the change only for the login tab, or also for other DSM tabs and home-screen shortcuts if the resources are shared?

Use the owner's assets or a new design with their approval. Do not bundle a default brand. For a favicon, favor one bold silhouette, high contrast, a square canvas, and readable shapes without fine text or excessive details. Show the icon on both light and dark browser tab backgrounds at actual 16px and 32px sizes, plus a larger preview. Obtain approval before production changes. Do not change any icon if the owner chooses to keep the default.

## 2. Discover actual resources first

Check current DSM version/build and supported Login Portal settings. If a supported favicon setting exists and meets the owner's requirements, use it. Otherwise obtain explicit authorization for an unsupported, build-specific presentation change. Keep an independent administrator recovery route and verify SSH host identity. Do not expose new network services, change certificates, or handle the owner's passwords or MFA codes.

In a clean browser inspect the genuine login document: enumerate `link[rel="icon"]`, any shortcut icon, and separately the optional `apple-touch-icon` and `mask-icon`. Record exact same-origin URLs and size descriptors, including query parameters. Retrieve each icon; confirm its actual format, dimensions and mapped local file. A browser can choose a PNG rather than the ICO, so changing only `/favicon.ico` may be ineffective. Do not change shared shortcut, mask or application icons unless the owner requested or agreed to the additional scope.

For orientation, one verified DSM 7.2.2-72806 Update 3 layout exposed these resources under `/usr/syno/synoman/webman/`:

| Relative path | Typical sizes |
| --- | --- |
| `favicon.ico` | Browser tab ICO |
| `resources/images/icon_dsm_16.png` | 16 × 16 |
| `resources/images/icon_dsm_32.png` | 32 × 32 |
| `resources/images/icon_dsm_48.png` | 48 × 48 |
| `resources/images/icon_dsm_64.png` | 64 × 64 |
| `resources/images/icon_dsm_96.png` | 96 × 96 |

This is an observed layout, not a supported API or a guarantee. Other variants, portals or releases may use different paths or formats. Only use verified actual resources. If a resource is shared with the desktop or a shortcut, explain the effect before changing it; if the owner wants a narrower change and it is not possible without altering login logic, keep the default instead. Never patch unknown builds blindly.

## 3. Prepare approved graphics offline

From the approved square master, generate PNG variants at the sizes the discovered links actually declare; for an ICO, encode several native sizes, usually 16, 32, 48, 64 and 96 pixels. Resize with a high-quality filter; check the 16px version remains distinct. Match actual image formats and the server's declared MIME type; do not rename a JPEG or HTML document to `.ico`. Verify with a local image decoder (including ICO frames). Create a candidate-file SHA-256 manifest; do not include stock system icons, the user's artwork, addresses or credentials in a public repo. The existing bundle validator is not an icon validator.

## 4. Deploy and recover safely

- Before changing anything, resolve each local destination to an exact allowlisted non-symlink regular file; verify version, URL-to-file correspondence, existing hash and owner/group/mode. Keep a restricted, verified original snapshot outside the web root and a separate previous known-good snapshot if themed. Preserve metadata and validate backup bytes. Stop if anything is unknown.
- Transfer only the approved generated icon files through the authorized admin channel; verify file types, dimensions and SHA-256. Recheck live hashes immediately before installation. Use same-directory temporary files and atomic per-file renames; preserve actual metadata. If any change or verification fails, restore **every** affected file from the verified backup through the independent admin route. Do not restart DSM/nginx merely for an icon change; leave all authentication and unrelated assets untouched.
- Fetch the exact declared URLs through the actual DSM HTTPS address, confirm HTTP 200, image formats, dimensions, and candidate byte hashes. Open a fresh browser context to verify the tab's actual icon and genuine login renders. A normal refresh may leave cached favicons; try a private tab or clear only the site-specific cached data with owner agreement. The owner performs any genuine login/MFA confirmation; never collect credentials or claim full login from an icon-only test.
- Document which files were installed, build, hashes, scope and recovery steps privately for the owner. Updates can overwrite these assets; inspect and revalidate the new build before applying again. Do not carry over any other owner's icon by default.
