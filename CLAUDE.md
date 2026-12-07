# culture-scroll

## Reprise de session (mémoire du projet)

Avant toute action, lire `SUIVI.md`, `PROJET.md` et `DROITS.md` (dépôt privé `culture-scroll-bibliotheque`, cloné à
côté de ce dépôt), puis les Guidelines V1.12 (`culture-scroll-bibliotheque/guidelines/Guidelines_V1.12.md`), la charte graphique `DIRECTION_ARTISTIQUE.md` (même dépôt privé, références visuelles dans `direction_artistique/`) et `atelier/ATELIER.md` (dépôt `culture-scroll-videos-1`).
**Documentaire de référence** : la version finale de Napoléon (publiée le 07/12/2026 ; vidéo dans le dépôt privé, `culture-scroll-bibliotheque/productions/napoleon-da/livrables/`) fixe le niveau d'exigence de toute nouvelle production ; la regarder avant de commencer. C'est une référence de qualité, **jamais un découpage ni une composition à reproduire**.
Mettre à jour `SUIVI.md` à l’issue de chaque étape importante. Ce dépôt est **public** : n’y écrire aucune information
confidentielle ni aucun secret.

Appli Culture Scroll (une page `index.html`, liste `B` des cartes), servie par GitHub Pages.
Tout en français avec l'utilisateur. Règles de production et de droits : Guidelines V1.12 (dépôt privé, `culture-scroll-bibliotheque/guidelines/Guidelines_V1.12.md`),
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
