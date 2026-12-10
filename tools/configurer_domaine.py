#!/usr/bin/env python3
"""Change l'adresse du site et bascule entre préproduction et production.

Le site est statique : son adresse absolue est écrite en dur dans quelques fichiers
(balise canonique, Open Graph, données structurées, sitemap, robots.txt, page 404).
Ce script les met tous à jour d'un coup, sans dépendance (Python 3.8 ou plus).

Exemples, à lancer depuis la racine du dépôt :

    # Mise en production sur le nom de domaine définitif (le site devient référençable)
    python3 tools/configurer_domaine.py --url https://www.exemple.sn/ --production

    # Site de test sur une autre adresse (reste en « noindex »)
    python3 tools/configurer_domaine.py --url https://test.exemple.sn/ --preproduction

    # Afficher la configuration actuelle
    python3 tools/configurer_domaine.py
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

RACINE = Path(__file__).resolve().parent.parent
CONFIG = RACINE / "tools" / "site.json"
FICHIERS = ["index.html", "404.html", "sitemap.xml", "robots.txt"]
BLOC_ROBOTS = re.compile(r"(<!-- robots:debut[^>]*-->\n).*?(<!-- robots:fin -->)", re.S)
META_PREPRODUCTION = '<meta name="robots" content="noindex, nofollow">\n'
META_PRODUCTION = '<meta name="robots" content="index, follow, max-image-preview:large">\n'


def normaliser(url: str) -> str:
    """Valide l'adresse et garantit une barre oblique finale."""
    parties = urlsplit(url.strip())
    if parties.scheme != "https" or not parties.netloc:
        sys.exit("Adresse invalide : attendu une adresse complète en https, par exemple https://www.exemple.sn/")
    if parties.query or parties.fragment:
        sys.exit("Adresse invalide : ni paramètres ni ancre.")
    # L'adresse est recopiée dans du HTML, du XML et du JSON : on refuse tout caractère qui pourrait les casser.
    if not re.fullmatch(r"[A-Za-z0-9.-]+(:[0-9]+)?", parties.netloc) or not re.fullmatch(r"[A-Za-z0-9._~/-]*", parties.path):
        sys.exit("Adresse invalide : seuls les lettres, chiffres, points, tirets, tildes et barres obliques sont acceptés.")
    chemin = parties.path if parties.path.endswith("/") else parties.path + "/"
    return f"https://{parties.netloc}{chemin}"


def main() -> None:
    analyseur = argparse.ArgumentParser(description="Configure l'adresse du site ADIDO et son mode (préproduction ou production).")
    analyseur.add_argument("--url", help="adresse publique du site, en https")
    mode = analyseur.add_mutually_exclusive_group()
    mode.add_argument("--production", action="store_true", help="autorise le référencement (retire le noindex)")
    mode.add_argument("--preproduction", action="store_true", help="interdit le référencement (noindex)")
    options = analyseur.parse_args()

    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    ancienne = config["url"]
    if not (options.url or options.production or options.preproduction):
        print(f"Adresse : {ancienne}\nMode    : {'production' if config['production'] else 'préproduction (noindex)'}")
        return

    nouvelle = normaliser(options.url) if options.url else ancienne
    production = options.production or (config["production"] and not options.preproduction)

    # On prépare d'abord tous les fichiers en mémoire : à la moindre anomalie, rien n'est écrit.
    resultats = {}
    for nom in FICHIERS:
        texte = (RACINE / nom).read_text(encoding="utf-8")
        if ancienne not in texte:
            sys.exit(
                f"L'adresse actuelle ({ancienne}) est introuvable dans {nom} : tools/site.json ne correspond plus "
                "aux fichiers. Corrigez « url » dans tools/site.json puis relancez. Rien n'a été modifié."
            )
        if nouvelle != ancienne:
            texte = texte.replace(ancienne, nouvelle)
        if nom == "index.html":
            if not BLOC_ROBOTS.search(texte):
                sys.exit("Bloc « robots » introuvable dans index.html. Rien n'a été modifié.")
            meta = META_PRODUCTION if production else META_PREPRODUCTION
            texte = BLOC_ROBOTS.sub(lambda m: m.group(1) + meta + m.group(2), texte)
        if nom == "sitemap.xml":
            texte = re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{datetime.date.today().isoformat()}</lastmod>", texte)
        resultats[nom] = texte
    for nom, texte in resultats.items():
        (RACINE / nom).write_text(texte, encoding="utf-8")

    config.update(url=nouvelle, production=production)
    CONFIG.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Adresse : {nouvelle}\nMode    : {'production (référençable)' if production else 'préproduction (noindex)'}")
    print("Fichiers mis à jour : " + ", ".join(FICHIERS) + ", tools/site.json")


if __name__ == "__main__":
    main()
