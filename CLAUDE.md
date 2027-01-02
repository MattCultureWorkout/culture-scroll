# culture-scroll

## Reprise de session (mémoire du projet)

Avant toute action, lire `SUIVI.md`, `PROJET.md` et `DROITS.md` (dépôt privé `culture-scroll-bibliotheque`, cloné à
côté de ce dépôt), puis les Guidelines V1.18 (`culture-scroll-bibliotheque/guidelines/Guidelines_V1.18.md`), la charte graphique `DIRECTION_ARTISTIQUE.md` (même dépôt privé, références visuelles dans `direction_artistique/`) et `atelier/ATELIER.md` (dépôt `culture-scroll-videos-1`).
**Documentaires de référence** : les versions finales de Napoléon (publiée le 07/12/2026) et de Victor Hugo (publiée le 08/12/2026) (vidéos dans le dépôt privé, `culture-scroll-bibliotheque/productions/napoleon-da/livrables/` et `productions/victor-hugo/livrables/`) fixent le niveau d'exigence de toute nouvelle production ; les regarder avant de commencer. Ce sont des références de qualité, **jamais un découpage ni une composition à reproduire**.
**Contrôles avant tout rendu (règles du 07/12/2026)** : partir du squelette `atelier/films/victor-hugo/` ; `python3 atelier/outils/lecture_surimpressions.py atelier/films/<slug>` doit renvoyer le code 0 (surimpressions lisibles ≥ 2 s, fiche finale dans ses zones de sécurité) ; titre adaptatif automatique (`echelle_titre()` de `da/charte.py`) ; prononciations dans `atelier/prononciation.json` ; détail : `DIRECTION_ARTISTIQUE.md` § 6, 8.2, 11, 12 et `atelier/ATELIER.md` (chaîne de production, étape 5).
**Pertinence narrative (règle permanente du 08/12/2026)** : conformité juridique, qualité technique et charte ne suffisent pas ; pour chaque plan, se demander « Cette image aide-t-elle réellement le spectateur à comprendre ce qui est dit à cet instant ? » ; sinon, revoir le choix (photographies d'archives d'abord ; cartes, schémas et caricatures jamais en remplissage ; détail : `DIRECTION_ARTISTIQUE.md` § 12).
**Montage (règle permanente du 11/12/2026, Guidelines V1.16 § 8.2, § 10, § 14)** : une image, une séquence (plusieurs cadrages successifs admis ; aucune reprise après la séquence, sauf rappel narratif déclaré dans `atelier/films/<slug>/rappels_narratifs.json`) ; pour chaque coupe, relever les mots de la voix qui justifient l'image (lien compris dès la première seconde) ; à la mention d'un livre, couverture vérifiée ou carton éditorial original sans logo ni quart d'anneau ; aucun effet typographique ajouté sans décision éditoriale ; `python3 atelier/outils/reprises_images.py atelier/films/<slug>` doit renvoyer le code 0 (bloquant dans `controle.py final`).
**Cadrage et mouvement (règle permanente du 12/12/2026, Guidelines V1.16 § 8.2, § 9.1, § 10, § 14)** : en plein écran, aucune marge parasite du document original (bande blanche, marge, cadre, légende gravée) pendant tout le plan ; chaque mouvement de caméra a une justification éditoriale (zooms lents et cadrages maîtrisés ; panoramique latéral seulement s'il sert la compréhension ou la découverte, justifié dans `atelier/films/<slug>/travellings.json`) ; cadrage de chaque plan animé vérifié à son début, à son milieu et à sa fin ; le sujet qui justifie une archive est immédiatement identifiable dans son cadrage final ; `python3 atelier/outils/cadrages.py atelier/films/<slug>` doit renvoyer le code 0 (bloquant dans `controle.py final`) et sa planche `controle/cadrages.jpg` être regardée.
**Écran titre et fiche finale (règle permanente du 13/12/2026, Guidelines V1.17 § 5, § 5.1, § 14)** : aucun sous-titre pendant que le carton d'ouverture est visible (titre dit par la voix, fondus compris) ; entrées de la fiche « Ce qu'il faut retenir » apparues de haut en bas, en synchronisation avec la voix, dates chronologiques ; contrôlé par `python3 atelier/outils/lecture_surimpressions.py atelier/films/<slug>` (code 0 exigé).
**Sobriété du sound design (règle permanente du 13/12/2026, Guidelines V1.17 § 11, § 14)** : impacts orchestraux (cuivres, timbale, cymbale) facultatifs, deux au plus par capsule, chacun justifié éditorialement et déclaré dans `atelier/films/<slug>/effets_sonores.json` ; aucun effet dramatique répétitif ; `python3 atelier/outils/sobriete_sonore.py atelier/films/<slug>` doit renvoyer le code 0 (bloquant dans `controle.py final`).
**Visuels indispensables (règle permanente du 02/01/2027)** : ordre obligatoire : angle provisoire → vérification des trois ou quatre visuels indispensables, droits et cadrage compris → validation du scénario → validation de la planche → voix et montage. Autorisation individuelle ou droits incertains : remplacer, ne pas demander. Règle de référence, à lire avant tout nouveau sujet : `DROITS.md` § 1.1 (dépôt privé `culture-scroll-bibliotheque`) ; renvois : Guidelines V1.18 § 11.5, `atelier/ATELIER.md` (étape préalable).
Mettre à jour `SUIVI.md` à l’issue de chaque étape importante. Ce dépôt est **public** : n’y écrire aucune information
confidentielle ni aucun secret.

Appli Culture Scroll (une page `index.html`, liste `B` des cartes), servie par GitHub Pages.
Tout en français avec l'utilisateur. Règles de production et de droits : Guidelines V1.18 (dépôt privé, `culture-scroll-bibliotheque/guidelines/Guidelines_V1.18.md`),
`DROITS.md` (même dépôt) et `atelier/ATELIER.md` (dépôt `MattCultureWorkout/culture-scroll-videos-1`).

- Vidéo Culture Workout : seulement si son rapport de droits est VALIDÉ (dépôt des vidéos, `rapports/<slug>.json`),
  avec le champ `cred:` (bouton « Sources et crédits »).
- Vidéo YouTube de tiers : seulement si elle figure au statut VÉRIFIÉ dans `sources_tierces.json`
  (chaîne du titulaire des droits ou chaîne officielle autorisée, intégration permise).
  Décision de l'éditeur (29/11/2026) : les 13 vidéos YouTube actuelles (« EN LIGNE AVANT CONTRÔLE ») sont provisoires et
  seront remplacées par des capsules Culture Workout ; leur audit juridique est abandonné, ne pas les vérifier.
- Le déploiement (`.github/workflows/pages.yml` → `outils/verifier_appli.py`) refuse sinon. Rien sur `main` sans validation de l'utilisateur.

Portabilité : l'appli est statique ; pour changer d'hébergeur (commercialisation : GitHub Pages n'est pas prévu pour un
service commercial), voir `outils/changer_hebergement.py`. Ne rien introduire qui dépende spécifiquement de GitHub Pages.
