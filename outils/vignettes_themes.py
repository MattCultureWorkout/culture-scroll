#!/usr/bin/env python3
"""Refait les vignettes carrées des thèmes de l'accueil (img/themes/<thème>.jpg) à partir des ressources VÉRIFIÉ
de la bibliothèque (dépôts privés culture-scroll-bibliotheque-fichiers-*, clonés à côté de ce dépôt).

  python3 outils/vignettes_themes.py [--biblio <dossier contenant les dépôts privés>]

Cadrage : carré entièrement à l'intérieur de l'image (aucune bande, aucune déformation), centré sur le sujet ;
paramètres et crédits dans img/themes/sources.json. Seule la vignette recadrée (720 × 720) est publiée.
"""
import json, os, sys
from PIL import Image

ICI = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
a = sys.argv[1:]
biblio = a[a.index('--biblio') + 1] if '--biblio' in a else os.path.dirname(ICI)
src = json.load(open(f'{ICI}/img/themes/sources.json', encoding='utf-8'))
for th, v in src['vignettes'].items():
    magasin, chemin = v['fichier'].split(':', 1)
    f = f'{biblio}/culture-scroll-bibliotheque-fichiers-{magasin[1:]}/{chemin}'
    im = Image.open(f).convert('RGB'); W, H = im.size
    cx, cy, cote = v['cadrage']['centre_x'], v['cadrage']['centre_y'], v['cadrage']['cote'] * W
    x0, y0 = cx * W - cote / 2, cy * H - cote / 2
    if x0 < 0 or y0 < 0 or x0 + cote > W or y0 + cote > H:
        sys.exit(f'{th} : le carré sort de l\'image')
    im.crop((round(x0), round(y0), round(x0 + cote), round(y0 + cote))).resize((720, 720), Image.LANCZOS) \
      .save(f'{ICI}/img/themes/{th}.jpg', quality=82, optimize=True, progressive=True)
    print(f'{th} : {v["id"]} ({W}×{H}) → carré de {round(cote)} px')
