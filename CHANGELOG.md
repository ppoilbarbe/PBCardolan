# Changelog

All notable changes to this project are documented in this file.
Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

Version numbers follow `YYYY.n`: the current year, followed by a sequence
number incremented for each release within that year.

## [Unreleased]

## [2026.18] - 2026-12-24

### Added
- Main pages: `description` META tag, set by the new `description` option of `do_header()`.

### Changed
- Pages: `author` META tag now holds a name instead of an e-mail address; `COPYRIGHT` META tag replaced by a `rel="license"` link to `/licence/`.
- Footer: the copyright end year is now the current year.
- PHP errors are no longer displayed by the pages themselves, only by `make livetest`.
- April images loaded over HTTPS.
- Favicon declared on every page instead of the home page only; the `favicon` option of `do_header()` is removed.
- Download tables: file size and date labels are now in French; common rendering for local files and external links.

### Removed
- Pages: obsolete `Expires` META tag and redundant HTTP cache headers; only `Cache-Control: no-cache` remains.
- Pages: `ROBOTS` META tags (`ALL` is the default, `NOARCHIVE` is mostly obsolete).
- Pages: `Keywords` META tags, along with the `keywords` option of `do_header()` and the `$keywords` parameter of `openHead()`.
- Unused code: `SITE_URL`, `PAGE_URL`, `SCRIPT_FILE` and `BASE_PATH` constants, `linkScript()`, `rss` and `javascript` options of `do_header()`, `html/jscript/` directory, commented-out visitor counter.

### Fixed
- Footer: the "Cul-de-Sac" tooltip of the home button was never displayed.
- `/mahjong/` page: the active button and the title link were those of Recettes; broken flagpedia.net link.
- `/blason/` page: the coat of arms link now opens in a new tab.
- `/cocktails/` page: typo in the title.

## [2026.17] - 2026-12-23

### Changed
- `html/links/data/links.txt`: APRIL entry now uses the "soutien" button as its image; description completed.
- `html/include/recipe_integration.lib.php`: each recipe section loads the `recipes.css` of its own directory (Cocktails used the one of Recettes), instead of an `@import` in `html/css/recipes.css`.
- Download links point directly to the files, moved from `html/sendfiles/` to `html/public_data/`.
- `/mahjong/` page: rules (PDF) and score sheet redone with free software, version 2.0; the score sheet is now a LibreOffice Calc file instead of an Excel one.

### Removed
- `html/send_file.php`, the `html/sendfiles/` directory and the download counter, along with the `Compter` key of the download data files.

### Fixed
- Recipe pages: browsers could keep using the old `recipes.css` after a PBRecipe export; its address now includes the version.

## [2026.16] - 2026-12-21

### Added
- `/links/` page: links are now listed in a table like the downloads, read from `html/links/data/links.txt` (APRIL and HOP), after a short introduction and the `banner-links.webp` banner (`img.Banner` style in `general.css`).
- `/download/` page: `banner-programs.webp` banner above the introduction.
- `/mahjong/` page: `banner-mahjong.webp` banner above the introduction.

### Changed
- `html/include/download.lib.php`: the key listing the entries can be chosen (`Telecharge` by default); the info line of a URL entry is omitted when it has no system, language or version. An entry with an image but no link text uses the image itself as the link.
- `tools/update_icons.py`: an icon whose destination extension differs from the source is converted to that format, with a per-icon `quality` (`Q90`); `banner-links.webp` and `banner-programs.webp` added.
- `tools/update_icons.py`: new `--local DIR` option to read the icons from a local PBIcons working copy instead of GitHub; `make update-icons` passes its options through `ARGS`.

### Removed
- `html/include/layout.lib.php`: unused `underConstruction()` function, and its `html/images/Construction.gif` image.

### Security
- `html/links/data/.htaccess`: the links data directory cannot be accessed from the web.
- New `html/public_data/` directory: files can be downloaded only by their exact URL; no directory listing or index page, hidden files and scripts are denied.

## [2026.15] - 2026-12-16

### Added
- `html/download/lib/file_download.txt`: PBKDEnliveTools and PBKittyConfigStudio added to the downloadable programs.
- `tools/update_icons.py`: `pbkdenlivetools.png` and `pbkittyconfigstudio.png` added to the icons synced from PBIcons.

### Changed
- `html/download/lib/file_download.txt`: downloadable programs reordered.
- `html/css/praetorians.css`: drop caps of the Praetorians page now use the QT StoryTime Caps font (subset limited to capitals A-Z, `html/fonts/QTStoryTimeCapsSubset.ttf`), loaded with `@font-face`; other characters fall back to Georgia. Drop cap size raised from 3.6em to 5em.
- `html/css/praetorians.css`: the signature of the Praetorians page now uses the Miama script font (`html/fonts/Miama-Regular.ttf`, SIL Open Font License 1.1, covers polytonic Greek); synthetic bold and letter spacing removed so the cursive letters stay joined.
- `html/licence/index.php`: the licence page now states the copyright for the QTStoryTimeCaps font (drop caps), and the Miama font (signature).

### Fixed
- `README.md`: the easter egg section no longer says a Ctrl/Cmd+click is needed on `pi.png`; a plain click opens `/praetorians/`.

### Security
- `html/fonts/.htaccess`: no directory listing for `/fonts/`; only font files (`.ttf`, `.otf`, `.woff`, `.woff2`) can be downloaded, every other file is denied.

## [2026.14] - 2026-11-29

### Added
- `html/include/download.lib.php`, `html/css/general.css`: when a program is available in more than one language, the flag list is replaced by a "Langues" button that shows the languages (flag and name) in a popup on hover or click; a single language still shows its flag alone, now with the language name as tooltip.
- `html/download/lib/file_download.txt`: PBoule description now links to the documents generated with the default configuration, published on GitHub Pages (https://ppoilbarbe.github.io/PBoule).

### Fixed
- `html/include/base.lib.php`: stylesheet links are now versioned with the file modification time (`?v=<mtime>`), so browsers reload a CSS file after it changes instead of using a stale cached copy.
- `html/download/lib/file_download.txt`: PBoule releases link corrected (`PBBoule` → `PBoule`), French typography and punctuation fixed in its description.

## [2026.13] - 2026-11-28

### Changed
- `html/download/lib/file_download.txt`: downloadable programs reordered (PBPrompt, PBRecipe and PBill moved up).
- `html/download/lib/file_download.txt`: PBill description reworded (sentences split, "no ads" added, link to the releases page for the APK file, French typography fixed).

### Removed
- PBPicat removed from the downloadable programs: it is obsolete, its features are now integrated into PBRenamer. Its entry in `html/download/lib/file_download.txt`, its icon `html/images/pbpicat.png` (and `.sha256`) and its sync entry in `tools/update_icons.py` are removed.

## [2026.12] - 2026-11-23

### Added
- `html/include/download.lib.php`: Android OS (code `A`) added to `OS_NAMES`, displayed with the new `html/images/LogoAndroid.png` logo.
- `html/download/lib/file_download.txt`: PBill (Android expense-sharing app, https://github.com/ppoilbarbe/PBill) added to the downloadable programs.
- `tools/update_icons.py`: `pbill.png` added to the icons synced from PBIcons (`programs/pbill-android.png`, resized to 128x128).

### Fixed
- `README.md`: typographical errors corrected.
- `html/download/lib/file_download.txt`: Vietnamese flag code corrected from `vi` to `vn` (ISO 3166 country code expected by flagcdn.com); `vi` is the language code and showed another flag.
- `tools/update_icons.py`: icons are now downloaded by commit SHA (resolved with `git ls-remote`) instead of branch name, since `media.githubusercontent.com` caches branch URLs, including 404s for freshly pushed files, for several minutes.

## [2026.11] - 2026-10-04

### Added
- `html/.well-known/org.flathub.VerifiedApps.txt`: Flathub website-verification file for the `net.cardolan.PBRenamer` app id, served under the `cardolan.net` domain (one token per line, `#` comments). Currently holds a placeholder all-zero UUID; replace it with the real token shown on the app's Flathub verification page before verification is triggered.
- `html/.well-known/.htaccess`: `Options -Indexes` to forbid any directory listing under `/.well-known/` (only exact file paths resolve, everything else returns 403), `Require all denied` on `.ht*`, and `ForceType text/plain` on the verification file. Requires the host to allow `AllowOverride Options`; if it does not, Apache will 500 and this needs a server-level `<Directory>` block instead.

### Changed
- `html/css/praetorians.css`: `.Praetorians-disk:hover` now caps the enlarged size at `min(1024px, 50vw)` instead of a flat `1024px`, so it no longer overflows the viewport width on narrower screens.
- Dev environment migrated from Conda to [pixi](https://pixi.sh): `environment.yml` replaced by `pixi.toml`/`pixi.lock` (PHP, gh, Python, ImageMagick, `linux-64` only — no CI on this repo). `Makefile`'s `CONDA_RUN` now runs `pixi run` (auto-installs the `pixi` binary itself if absent), and `venv`/`venv-update` now call `pixi install`/`pixi update`.

## [2026.10] - 2026-08-07

### Added
- `tools/update_icons.py`: `the-one-disk.png` added to the icons synced from PBIcons (`cardolan/the-one-disk.png`, copied as-is).
- `html/praetorians/index.php`, `html/css/praetorians.css`: `the-one-disk.png` now displayed in the page's top-right corner. It scrolls with the page content rather than staying fixed to the viewport; its size scales with viewport width (`clamp(96px, 20vw, 320px)`) and it slides under the manuscript card on narrow windows (negative `z-index`, contained locally via `isolation: isolate` on `.ZoneCentre:has(.Incunable)` so it doesn't escape to the page's root stacking context and block pointer events on `.body-layout`). Hovering shows it at its native 1024x1024 scale, rising above the text.

### Changed
- `html/index.php`, `html/css/pi-egg.css`: the `pi.png` easter egg link now opens `/praetorians/` on a plain click. The Ctrl/Cmd+click requirement (2026.9) and the long-touch-press addition on top of it (see previous entry, now superseded) are both removed — too unintuitive for some users.
- `html/praetorians/index.php`: full rewrite of the prose preceding the credo, now voiced in the first person by the Praetorians themselves — boastful, addressing the reader directly — rather than as a detached third-person essay. The drop-cap first letters of the seven paragraphs spell CERBERE (French word for Cerberus).
- `html/images/home-hobbit.png`: resynced from PBIcons (upstream image updated).

### Fixed
- `html/include/recipe_integration.lib.php`: `recipe_body()` matched `$navButtons` entries against the image-based `$b[0]` identifier (e.g. `'btn-recipes'`) instead of the type strings (`"recettes"`/`"cocktails"`) passed by PBRecipe, so the match always failed. As a result, the sidebar button for the Cocktails and Recettes sections was never marked active (always shown in its "outside section" state) and the top banner title was rendered as plain text instead of a link back to the section entry. Now matches against the button's URL slug (`$b[2]`) instead.
- `html/index.php`, `html/css/general.css`: the April.org support banner on the home page was left-aligned instead of centered, because `<div id="Sindarin-modal">` is nested inside the enclosing `<p align="center">` — invalid HTML (block content inside a `<p>`) that makes browsers auto-close the paragraph right before the `<div>`, silently dropping the banner (and everything after it) out of the centered container. Now centered directly via a dedicated CSS class (`img.HomeApril { display: block; margin: 0 auto; }`) instead of relying on the paragraph's alignment.

## [2026.9] - 2026-07-14

### Added
- `html/praetorians/index.php`, `html/css/praetorians.css`: new easter egg page, reachable only through the `pi.png` link on the home page, not part of the navigation menu. Browser tab title in Greek ("ὁ Κέρβερος τῶν Πραιτωριανῶν"). Illuminated-manuscript ("incunable") styling: page title ("Les Prétoriens") in large, small-caps, accent-colored type; drop cap on each prose paragraph; a credo (a tech/surveillance-flavored paraphrase of Tolkien's Ring-verse) displayed as a distinct block with its original line breaks preserved, in a Greek-capable serif font; closing signature ("οἱ Πραιτωριανοί") in large bold type, paired with `praetorians-watcher.png` (a nod to HAL 9000's red eye from *2001: A Space Odyssey*) placed to its left in a flex row, both vertically centered on each other; `praetorians-background.jpg` (a circuit-board pattern) tiled behind the manuscript via `.ZoneCentre:has(.Incunable)`, scoped to this page only.
- `html/css/pi-egg.css`, `html/index.php`: easter egg on the home page — `pi.png` (9x9, white 3px drop shadow) is shown bottom-right on every page load, then fades out and becomes unclickable after 5 seconds (pure CSS `@keyframes` + `pointer-events`). While visible, only a Ctrl/Cmd+click opens `/praetorians/`; a plain click does nothing. The click is always intercepted and, on Ctrl/Cmd, navigation is done via `window.location.href` rather than letting the browser follow the link natively — otherwise Ctrl/Cmd+click always opens a new tab regardless of `target`. A nod to the old floating logo from `jscript/pi.js` (1999).
- `tools/update_icons.py`: `pi.png` and `praetorians-background.jpg` added to the icons synced from PBIcons (`cardolan/pi-small.png`, `cardolan/praetorians-background.jpg`, both copied as-is).
- `README.md`: new "Easter egg — π / Prétoriens" section documenting the feature, noting it revives an idea already present in the original 1999 site (`pi.js`'s floating logo) that had been broken for years, and its references to the film *Traque sur Internet* (*The Net*, 1995) and, in keeping with the site's Tolkien identity, to *The Lord of the Rings*' Ring-verse.

### Changed
- `html/css/barre.css`: sidebar nav button boxes switched from a non-square footprint (`53x64`, `44x52` on ≤420px screens) to square (`64x64`, `32x32` on ≤420px screens), since all button icons are now square 128x128 images synced from PBIcons and any future one will be too; the two `--barre-btn-w`/`--barre-btn-h` variables are merged into a single `--barre-btn-size`. `object-fit: contain` is kept as a safety net in case a future icon isn't square.
- `tools/update_icons.py`: `praetorians-watcher.png` entry moved to keep the `ICONS` dict alphabetically sorted by destination filename.

### Removed
- `html/jscript/pi.js` and `html/images/pi.gif`, `pi2.gif`: antique 1999 floating-logo script and its images, replaced by the CSS-only easter egg (see Added); `pi.js` was already effectively dead code (relied on `document.layers`/`document.all`, long-gone browser APIs).

### Fixed
- `LICENSE`: removed the custom copyright/summary preamble that preceded the official CC BY-NC-SA 4.0 legal text, which was preventing GitHub's license detector (`licensee`) from recognizing the license; the copyright notice and contact address are now in `README.md` instead.

## [2026.8] - 2026-07-11

### Added
- `html/css/barre.css`: sidebar nav buttons now use a single 64x64 image per button (`cocktails.png`, `liens.png`, `mahjong.png`, `programmes.png`, `recettes.png`); the normal/hover/active-section looks (drop shadow, "pressed" look, grayscale) are recreated purely in CSS instead of three baked-in image variants.
- `tools/update_icons.py`, `Makefile`: `btn-cocktails`, `btn-links`, `btn-mahjong`, `btn-programs`, `btn-recipes` added to the list of icons synced from PBIcons (`cardolan/` directory) and resized to 128x128.
- `Makefile`: `favicon` target, generates a multi-size `html/images/favicon.ico` (16 to 256px) from `html/images/pbcardolan-full.png`; depends on that file, itself fetched via `update-icons` if missing.
- `tools/update_icons.py`: `home-hobbit.png` added to the icons synced from PBIcons, resized to a 128px width (not square) from `cardolan/hobbit-home-button-big.png`.
- `environment.yml`: `python` and `imagemagick` added as conda dependencies, used by `tools/update_icons.py` and the `favicon` target.
- `README.md`: new "Dépendances" section under "Développement", documenting the tools required for each `Makefile` target.

### Changed
- `html/images/cocktails.png`, `liens.png`, `mahjong.png`, `programmes.png`, `recettes.png`: the antique 1999 button images — already reduced from three variants (`-up`/`-over`/`-down`) to one per button — are now replaced altogether by newer 128x128 icons synced from PBIcons, renamed with an English `btn-` prefix (`btn-cocktails.png`, `btn-links.png`, `btn-mahjong.png`, `btn-programs.png`, `btn-recipes.png`); `html/include/nav_buttons.lib.php` updated accordingly.
- `html/css/barre.css`: sidebar nav button images are now sized to the button box with `object-fit: contain` to avoid distortion now that source icons (128x128) no longer match the button's non-square footprint (53x64); `overflow: hidden` dropped from `.Btn1`…`.Btn5` so the hover/active "pressed" translation no longer crops icons whose artwork reaches the edges; shadow offset/blur increased from 3px to 5px for visibility.
- `html/images/PB-Soft.ico` renamed to `html/images/favicon.ico` (standard favicon name), regenerated in multiple sizes (16 to 256px) from `pbcardolan-full.png`; `html/index.php` updated accordingly.
- `tools/update_icons.sh` rewritten as `tools/update_icons.py`: pure Python 3 (standard library only, no dependency), a single `ICONS` dict keyed by destination filename processed in one loop instead of three near-identical bash loops; prints the number of icons actually updated at the end.
- `Makefile`: `update-icons` and `favicon` targets now run through `$(CONDA_RUN)` like the other targets, for consistency (Python and ImageMagick are now conda dependencies, see Added).

### Removed
- `html/jscript/boutons.js` and the `-up`/`-over`/`-down` nav button image variants (`cocktails`, `liens`, `mahjong`, `programmes`, `recettes`): replaced by CSS-driven states on a single image (see Added).
- `preloadNavImages()` (`layout.lib.php`) and the `buttons` option of `do_header()`: no longer needed once there are no `-over`/`-down` images to preload.
- `html/images/cocktails.xcf`, `liens.xcf`, `mahjong.xcf`, `programmes.xcf`, `recettes.xcf`: antique 1999 GIMP sources for the retired `-up`/`-over`/`-down` button variants, no longer needed.
- `html/images/PB-Soft.jpg`, `LogoPhP_150x100_Paypal.jpg`: unused, unreferenced anywhere in the project.
- `html/images/home.png`: antique icon, superseded by `home-hobbit.png`, unreferenced anywhere in the project.
- `tools/update_icons.sh`: replaced by `tools/update_icons.py` (see Changed).

## [2026.7] - 2026-07-10

### Added
- `Makefile`: `update-icons` target to refresh `html/images/*.png` from the PBIcons repository.
- `tools/update_icons.sh`: downloads the source images from `ppoilbarbe/PBIcons` (via Git LFS), resizes any file larger than 128x128 down to that size, and skips files whose source content hasn't changed since the last run (SHA-256 hash cached in `html/images/<file>.sha256`, version-controlled).
- `tools/update_icons.sh`: also downloads `html/images/pbcardolan-full.png` and `Sindarin.jpg` as-is (no resizing), from the PBIcons repository.
- `html/images/pbpicat.png`, `pbprompt.png`, `pbrecipe.png`, `pbregisteractivity.png`, `pbrenamer.png`: new icons synced from PBIcons.

### Changed
- `html/images/pbcardolan.png`, `pbicons.png`: resynced from PBIcons and resized to 128x128.

### Fixed
- `html/images/pbcardolan-full.png`: restored, wrongly removed in 2026.6 while still referenced by the `/blason/` page.

## [2026.6] - 2026-07-10

### Added
- `html/download/`: new `PBIcons` entry (raster images/icons and their SVG vectorization), with `pbicons.png` image.
- `html/download/lib/file_download.txt`: `PBRegisterActivity` entry now links to its GitHub releases page.

### Changed
- `LICENSE`: replaced with the full CC BY-NC-SA 4.0 legal text (was a hand-written summary), so GitHub correctly detects the license instead of showing "Other".
- `/blason/` page: fixed Sindarin place names — "Fontgrise (Hoarwell)" corrected to "la Mitheithel (la Fontgrise)", "Hauts des Galgals" corrected to "Tyrn Gorthad (les Hauts-des-Galgals)".
- Home page: removed the obsolete "Optimisé pour une résolution minimale de 1024x768" mention.
- `html/download/lib/file_download.txt`: fixed incorrect releases links for `PBPicat` (was pointing to `PBRenamer`), `PBRecipe` (was pointing to `PBBoule`), and `PBPrompt` (wording).

### Removed
- `html/images/pbcardolan-full.png`: original-size image now lives in the `PBIcons` repository, it does not belong here.

## [2026.5] - 2026-07-02

### Added
- `html/download/`: `pbcardolan.png` image for the PBCardolan download entry.
- Home page: `pbcardolan.png` logo (64px) in the header, replacing the "Cardolan" text, linking externally to the Fandom wiki page.
- New `/blason/` page explaining the Cardolan emblem's symbolism (tree, stars, mountains, crown), displaying `pbcardolan-full.png` linked to the Fandom wiki. The footer's Cul-de-Sac icon now links here instead of the home page.
- `README.md`: site and sub-sites overview (reference to PBRecipe).
- Home page: clicking the Sindarin banner image now opens a modal with the French translation of the Tengwar phonetic-English text. No visual indication (no link, no cursor change) hints that the image is clickable.
- `general.css`: modal (overlay + box) styling, aligned with the site palette.

### Changed
- Home page: `Sindarin.jpg` (new high-resolution version) now displayed at 60% of the page width.
- `html/images/Sindarin.jpg` replaced again by an even higher-resolution version.

### Fixed
- `/download` page: several links (Github, flagpedia.net, README, releases, tinyMediaManager) used `<a src="...">` instead of `<a href="...">`, making them non-clickable and unstyled.

### Removed
- `html/images/FondFondPage.jpg` (unused).
- Unused `html/images/Sindarin-16x9.jpg` and `Sindarin-21x9.jpg` crop variants.

## [2026.4] - 2026-07-01

### Added
- `LICENSE` file at the repository root: HTML/site source code, text content (recipes, cocktails, editorial content) and all images/icons are licensed under CC BY-NC-SA 4.0.
- `html/licence/index.php`: dedicated page detailing the licensing terms, linked from the footer.
- `imageLink()` (`base.lib.php`): new `$linkTarget` parameter to open a link in a new tab (`target="_blank" rel="noopener"`).
- `openPage()` (`layout.lib.php`): section title in the header is now a clickable link to the active sub-site.
- `openHead()` (`layout.lib.php`): `viewport` meta tag for responsive rendering.
- `Makefile`: `deploy` target (`sitecopy`).

### Changed
- Footer copyright notice: "Tous droits réservés" replaced by "CC BY-NC-SA", linking to `/licence/`.
- Home page: "Cardolan" link now points to the Fandom wiki page (`lotr.fandom.com`) instead of a local anchor.
- April.org banners (`index.php`, footer) now open in a new tab.
- Footer (`FondPage`): reduced padding and top margin for a more compact layout.
- Home icon changed from `home.png` to `home-hobbit.png`.
- `.gitignore`: exclude `html/cocktails/`.

## [2026.3] - 2026-05-19

### Removed
- Sous-site cocktails retiré de ce dépôt : `html/cocktails/index.php` et les images GIF associées (cocktails migrés en sous-site indépendant, comme les recettes).

### Fixed
- `download.lib.php` : attributs `onmouseover`/`onmouseout` concaténés par erreur dans la valeur `href`, cassant les liens de téléchargement (`ReglesMahJong.pdf`, `CalculMahjong.zip`).

## [2026.2] - 2026-05-19

### Added
- `$navButtons` : colonne `title` (index 4) pour le titre affiché dans le bandeau, indépendamment de l'identifiant technique du sous-site.
- `Makefile` : `livetest` dépend désormais de `stop` — l'ancien serveur est toujours arrêté avant d'en démarrer un nouveau.
- `Makefile` : note dans l'aide sur les paquets système requis (`php-mysql`, `php-mbstring`) pour `make livetest NOCONDA=1`.

### Changed
- Images de boutons de navigation converties de GIF en PNG ; état normal renommé de `Btn N.gif` en `name-up.png` (suffixes `-up`, `-over`, `-down`).
- Images logos OS (Linux, Windows, MacOS) et `home` converties de GIF en PNG.
- `recipe_integration.lib.php` : `recipe_body()` déduit le titre affiché et l'index du bouton actif depuis `$navButtons` au lieu de valeurs codées en dur.
- `html/css/recipes.css` : suppression de l'écrasement erroné de `--clr-primary` par `#D0D0D0` (gris illisible sur fond beige) ; ajout des variables `--radius` et `--shadow` manquantes.
- Palette CSS : bandeau d'en-tête et barre de navigation éclaircis (`--clr-header` : `#3A2E26` → `#8C5238` ; `--clr-sidebar` : `#26211D` → `#6B3F2B` ; dégradé ajusté) tout en conservant un contraste suffisant avec le texte ivoire.

### Removed
- Anciennes images GIF de boutons (`Btn1`–`Btn5` et variantes), logos OS GIF, `home.gif`, et images de mise en page obsolètes (`ZoneHaut`, `ZoneBas`, etc.).

## [2026.1] - 2026-01-01

- Version initiale modernisée : remise au goût du jour du PHP et des CSS, normalisation des noms de fichiers et variables, intégration du module recettes PBRecipe.
