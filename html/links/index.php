<?php
/**
 * links/index.php — Useful links, read from data/links.txt.
 */
ini_set('display_errors', 1);
ini_set('display_startup_errors', 1);
error_reporting(E_ALL);
require_once $_SERVER['DOCUMENT_ROOT'] . '/include/site.lib.php';
require_once includePath('download.lib.php');

do_header('Quelques liens plus ou moins utiles', ['keywords' => 'Liens,Français']);
?>
<body>
<?php
do_page_open('Liens', 4);
?>
<p><img class="Banner" src="/images/banner-links.webp" alt="Liens"></p>

<p>Voici quelques liens glanés au fil du temps : des associations, des
projets et des sites qui me semblent mériter le détour. Ils ne sont pas
classés par ordre d'importance, chacun pourra y trouver ou non son bonheur.<br>
Ce sont avant tout des liens qui peuvent être utiles, que ce soit pour
s'informer, défendre ses droits ou simplement découvrir autre chose.</p>
<?php
renderDownloadTable('data/links.txt', 'Download', 'Lien');

do_footer();
?>
</body>
</html>
