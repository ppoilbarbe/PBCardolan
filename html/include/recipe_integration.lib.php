<?php
/**
 * recipe_integration.lib.php — Integration shim for PBRecipe sub-sites.
 *
 * When PBRecipe is deployed as a sub-directory of this site it detects this
 * file via a relative path and calls the three functions below instead of
 * rendering its own standalone HTML skeleton.  All visual chrome (navigation,
 * footer, CSS) is therefore provided here for site-wide coherence.
 *
 * Usage (called by PBRecipe's index.php):
 *
 *   recipe_header($type)   — before <body>  : DOCTYPE + <head>…</head>
 *   <body>
 *   recipe_body($type)     — after  <body>  : navigation chrome
 *   … recipe content …
 *   recipe_footer($type)   — before </body> : footer
 *   </body></html>
 *
 * @param string $type  Recipe section label (e.g. the SITE_TITLE constant from
 *                      PBRecipe's config.php).  Used as the page sub-title.
 */
if (isset($_RECIPE_INTEGRATION_LIB_INC)) return;
$_RECIPE_INTEGRATION_LIB_INC = 1;

require_once $_SERVER['DOCUMENT_ROOT'] . '/include/site.lib.php';

/**
 * Outputs DOCTYPE + <head>…</head>.  Call before <body>.
 */
function recipe_header(string $type): void
{
    if ($type == "recettes")
    {
      $html_title = 'Recettes — Pour les affamés';
      $description = 'Recettes de cuisine faciles à consulter, avec leurs ingrédients et leur préparation.';
    }
    elseif ($type == "cocktails")
    {
      $html_title = 'Cocktails — Pour les assoiffés';
      $description = 'Recettes de cocktails et de mocktails, avec leurs ingrédients et leur préparation.';
    }
    else
    {
      $html_title = $type;
      $description = '';
    }
    do_header($html_title, [
        'description' => $description,
        // Loaded directly, not with @import: linkStylesheet() adds the version
        // that makes browsers reload it after each PBRecipe export.
        'css' => ["/$type/css/recipes.css", '/css/recipes.css'],
    ]);
}

/**
 * Renders the navigation chrome just after <body>.
 * Button index 2 (0-based) = Btn3 "Recettes: Pour les affamés".
 */
function recipe_body(string $type): void
{
    global $navButtons;
    $btn = current(array_filter($navButtons, fn($b) => trim($b[2], '/') === $type));
    $title = $btn[4] ?? $type;
    $index = $btn ? array_search($btn, $navButtons) : -1;
    do_page_open($title, $index);
}

/**
 * Renders the page footer just before </body>.
 */
function recipe_footer(string $type): void
{
    do_footer();
}
