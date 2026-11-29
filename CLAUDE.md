# culture-scroll

Appli Culture Scroll (une page `index.html`, liste `B` des cartes), servie par GitHub Pages.
Tout en français avec l'utilisateur. Règles de production et de droits : dépôt `MattCultureWorkout/culture-scroll-videos-1`,
`atelier/guidelines/Guidelines_V1.2.md` et `atelier/ATELIER.md`.

- Vidéo Culture Workout : seulement si son rapport de droits est VALIDÉ (dépôt des vidéos, `rapports/<slug>.json`),
  avec le champ `cred:` (bouton « Sources et crédits »).
- Vidéo YouTube de tiers : seulement si elle figure au statut VÉRIFIÉ dans `sources_tierces.json`
  (chaîne du titulaire des droits ou chaîne officielle autorisée, intégration permise).
- Le déploiement (`.github/workflows/pages.yml` → `outils/verifier_appli.py`) refuse sinon. Rien sur `main` sans validation de l'utilisateur.
