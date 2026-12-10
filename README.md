# ADIDO – Librairie familiale · site vitrine

Site d'une page pour la librairie ADIDO (Rue BB 35, Baobab, Dakar, face à la pharmacie Daya).
HTML et CSS statiques : aucun JavaScript, aucune dépendance, aucune étape de compilation.
On peut l'héberger tel quel sur n'importe quel hébergeur de fichiers statiques.

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `index.html` | La page, avec les balises de référencement et les données structurées |
| `404.html` | Page « introuvable » |
| `assets/css/style.css` | Feuille de style |
| `assets/img/` | Photos (WebP + JPEG de secours), image de partage, icônes |
| `assets/fonts/` | Police Manrope auto-hébergée (licence OFL jointe) |
| `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `site.webmanifest` | Icônes |
| `robots.txt`, `sitemap.xml` | Fichiers pour les moteurs de recherche |
| `tools/configurer_domaine.py`, `tools/site.json` | Changement d'adresse et passage en production |
| `.nojekyll` | Indique à GitHub Pages de servir les fichiers sans transformation |

## Voir le site en local

```bash
python3 -m http.server 8000
# puis ouvrir http://localhost:8000/
```

## État actuel : préproduction

Le site est configuré pour l'adresse de test indiquée dans `tools/site.json` et porte une balise
`noindex` : les moteurs de recherche ne le référencent pas tant qu'il sert à la validation.

**Site de test : <https://ysosthene.github.io/adido-librairie/>**

Il est servi par GitHub Pages depuis la branche `gh-pages`, qui est une copie de `main`.
Pour mettre le site de test à jour après une modification :

```bash
git push origin main
git push origin main:gh-pages
```

On peut aussi régler GitHub Pages sur la branche `main` (*Settings → Pages*) puis supprimer `gh-pages` :
un seul `git push` suffit alors.

## Passer en production

1. Choisir le nom de domaine définitif et le brancher sur l'hébergeur (voir plus bas).
2. Lancer, depuis la racine du dépôt :

   ```bash
   python3 tools/configurer_domaine.py --url https://www.exemple.sn/ --production
   ```

   Le script remplace l'adresse dans `index.html`, `404.html`, `sitemap.xml` et `robots.txt`,
   retire le `noindex` et met à jour la date du sitemap.
3. Valider (`git commit`) et pousser.

Pour revenir en arrière : `python3 tools/configurer_domaine.py --preproduction`.

## Héberger gratuitement

- **GitHub Pages** (dépôt public) : *Settings → Pages → Deploy from a branch → `main` / `/ (root)`*.
  Adresse obtenue : `https://<compte>.github.io/<dépôt>/`. Un nom de domaine personnalisé se règle
  au même endroit.
- **Cloudflare Pages** ou **Netlify** (dépôt public ou privé) : relier le dépôt, laisser la commande de
  construction vide et indiquer `/` comme dossier de sortie.

`index.html` n'utilise que des chemins relatifs : la page fonctionne aussi bien à la racine d'un domaine
que dans un sous-dossier. Seule `404.html` contient l'adresse complète du site (elle peut être servie depuis
n'importe quel chemin) : elle ne s'affiche correctement que sur l'adresse configurée par le script.

## Référencement : ce qui est en place

- Titre et description rédigés pour la recherche locale (« librairie », « fournitures scolaires », « Baobab, Dakar »).
- Données structurées `BookStore` (schema.org) : nom, adresse, coordonnées GPS, téléphone, horaires, moyen de paiement.
- Balise canonique, Open Graph (aperçu lors d'un partage WhatsApp ou Facebook), `sitemap.xml`, `robots.txt`.
- Page légère : pas de script, une seule police (25 Ko), images adaptées à la taille de l'écran, chargement différé de la photo du bas.
  Les navigateurs très anciens (antérieurs à 2020) affichent la page sans les espacements entre certains éléments, mais elle reste utilisable.
- Balisage sémantique et accessible : un seul `h1`, titres hiérarchisés, textes alternatifs, lien d'évitement, navigation au clavier, contrastes de texte conformes AA.

## Référencement : ce qu'il reste à faire après la mise en production

1. **Fiche Google de l'établissement** : y renseigner l'adresse du site. C'est le levier principal en recherche locale.
2. **Cohérence nom / adresse / téléphone** : garder exactement les mêmes informations sur le site, la fiche Google et les réseaux sociaux.
3. **Google Search Console** : déclarer le site et soumettre `sitemap.xml`.
4. Tester la page dans l'outil « Test des résultats enrichis » de Google pour contrôler les données structurées.

## Modifier le contenu

- **Horaires** : à changer à deux endroits de `index.html`, le tableau de la section « Nous trouver » et le bloc
  `openingHoursSpecification` des données structurées.
- **Téléphone / WhatsApp** : rechercher `221778065910` dans `index.html` (liens `tel:` et `wa.me`, données structurées),
  puis le numéro affiché, écrit avec des espaces insécables : `77&nbsp;806&nbsp;59&nbsp;10` (trois fois), et
  `77 806 59 10` dans la balise de description.
- **Note Google** : la mention « 5/5 sur Google · 6 avis, novembre 2026 » est écrite à la main ; la mettre à jour
  ou la retirer quand elle n'est plus exacte.
- **Photos** : remplacer les fichiers de `assets/img/` en gardant les mêmes noms et proportions
  (rayons en 4:3, entrée en carré).

## Sécurité

La page déclare une politique de sécurité du contenu (balise `Content-Security-Policy`) qui n'autorise que les
fichiers du site lui-même. Si l'on ajoute un jour un script ou un service externe (statistiques, carte intégrée),
il faudra l'y autoriser explicitement.

## Crédits

- Police : Manrope, © The Manrope Project Authors, SIL Open Font License 1.1 (`assets/fonts/LICENCE-Manrope.txt`).
- Photos : librairie ADIDO.
