#!/usr/bin/env python3
"""Migration de l'hébergement (ex. commercialisation) : remplace l'adresse de base des médias dans index.html.

  python3 outils/changer_hebergement.py https://mattcultureworkout.github.io/ https://medias.exemple.fr/

L'appli est entièrement statique (index.html + vidéos MP4 + affiches JPG + crédits JSON) : elle peut être servie par
n'importe quel hébergeur ou CDN. Les sites prêts à déposer sont produits par les contrôles de publication :
`outils/verifier_appli.py _site` (appli) et `atelier/outils/site_valide.py _site` (vidéos, crédits, rapports).
Les deux contrôles s'exécutent sans GitHub : les lancer avant tout dépôt chez un autre hébergeur.
"""
import sys

old, new = sys.argv[1], sys.argv[2]
s = open('index.html', encoding='utf-8').read()
n = s.count(old)
open('index.html', 'w', encoding='utf-8').write(s.replace(old, new))
print(f'{n} adresse(s) remplacée(s). Relancer ensuite outils/verifier_appli.py (adapter PROPRIO / REGISTRE_ANT si les rapports changent d’adresse).')
