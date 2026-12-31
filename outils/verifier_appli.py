#!/usr/bin/env python3
"""Contrôle de l'appli avant publication (exécuté par GitHub Actions, sans dépendance).

  python3 outils/verifier_appli.py <dossier_de_sortie>

- Chaque vidéo Culture Workout (mp4) doit avoir un rapport VALIDÉ dans son dépôt d'hébergement
  (rapports/<slug>.json) avec un lien « cred » vers ses crédits, ou figurer, fichier exact, dans
  rapports/ANTERIEURES.json (vidéos antérieures au contrôle, en attente de correction).
- Chaque vidéo YouTube de tiers doit figurer dans sources_tierces.json au statut VÉRIFIÉ
  (le statut « EN LIGNE AVANT CONTRÔLE » n'est plus admis depuis le 06/12/2026 : vidéos provisoires retirées).
Si une condition échoue, rien n'est déployé. Sinon le site est copié dans le dossier de sortie.
"""
import hashlib, json, os, re, shutil, sys, urllib.request

PROPRIO = 'MattCultureWorkout'
REGISTRE_ANT = f'https://raw.githubusercontent.com/{PROPRIO}/culture-scroll-videos-1/main/rapports/ANTERIEURES.json'


def get_json(url):
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.loads(r.read())
    except Exception:
        return None


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main(out):
    s = open('index.html', encoding='utf-8').read()
    loc = os.environ.get('CW_ANTERIEURES')            # essai local : chemin du fichier
    ant = (json.load(open(loc)) if loc else get_json(REGISTRE_ANT)) or {'videos': []}
    erreurs, ok = [], []
    for m in re.finditer(r"\{t:'([^']+)'[^\n]*", s):
        ligne, titre = m.group(0), m.group(1)
        mp4 = re.search(r"mp4:'([^']+)'", ligne)
        if mp4:
            url = mp4.group(1)
            mm = re.match(r'https://mattcultureworkout\.github\.io/([^/]+)/videos/([^/]+)\.mp4', url)
            depot, slug = (mm.group(1), mm.group(2)) if mm else ('culture-scroll', os.path.splitext(os.path.basename(url))[0])
            tol = [v for v in ant['videos'] if v['depot'] == depot and v['fichier'] == f'videos/{slug}.mp4']
            if not mm and tol and os.path.exists(f'videos/{slug}.mp4') and sha(f'videos/{slug}.mp4') != tol[0]['sha256']:
                tol = []
            rep = get_json(f'https://raw.githubusercontent.com/{PROPRIO}/{depot}/main/rapports/{slug}.json')
            if rep and rep.get('statut') == 'VALIDÉ':
                if "cred:'" not in ligne:
                    erreurs.append(f'{titre} : vidéo validée sans lien « Sources et crédits » (champ cred)')
                else:
                    ok.append(f'{titre} : VALIDÉ')
            elif tol:
                ok.append(f'{titre} : antérieure au contrôle (tolérée, non validée)')
            else:
                erreurs.append(f'{titre} : aucune validation des droits pour {url}')
    reg = json.load(open('sources_tierces.json', encoding='utf-8'))
    statut = {v['id']: v['statut'] for v in reg['videos']}
    for vid in re.findall(r"v:'([\w-]{11})'", s) + re.findall(r"\['([\w-]{11})','", s):
        st = statut.get(vid)
        if st == 'VÉRIFIÉ':
            ok.append(f'YouTube {vid} : {st}')
        else:
            erreurs.append(f'YouTube {vid} : {st or "absente de sources_tierces.json"} (titulaire des droits non vérifié)')
    for x in ok:
        print('ok      ', x)
    for e in erreurs:
        print('::error::' + e)
    if erreurs:
        sys.exit('Déploiement annulé : contrôle de l’appli non satisfait (le site en ligne reste inchangé).')
    os.makedirs(out, exist_ok=True)
    for f in ('index.html', '.nojekyll'):
        if os.path.exists(f):
            shutil.copy2(f, f'{out}/{f}')
    for d in ('videos', 'img'):   # img/ : vignettes des thèmes (sources dans img/themes/sources.json)
        if os.path.isdir(d):
            shutil.copytree(d, f'{out}/{d}', dirs_exist_ok=True)
    print('site prêt')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '_site')
