# LUMEN — Carte mentale interactive

Une carte mentale autonome, navigable et éditable qui documente tout le projet **LUMEN** : les 9 modules Python, les 13 méthodes, les mécaniques de jeu, l’organisation, les assets et la feuille de route.

Aucun serveur, aucune dépendance, aucun build : trois fichiers HTML/CSS/JS et un fichier de données.

---

## Contenu

| Élément | Nombre |
|---|---|
| Branches principales | 9 |
| Nœuds | 132 |
| Modules Python documentés | 9 |
| Méthodes / fonctions | 13 |
| Assets référencés | 30 |
| Aperçus d’images | 15 |
| Extraits de code | ~40 |

Les 9 branches :

1. **Vue d’ensemble** — concept, stack, commandes, état du prototype.
2. **Organisation** — arborescence, flux d’exécution, scripts Git, conventions.
3. **Modules Python** — `settings.py`, `main.py`, `player.py`, `animation.py`, `spriteSheetCutter.py`, `camera.py`, `map.py`, `inventory.py`, `lantern.py`.
4. **Mécaniques** — déplacement, collisions, caméra, rendu, profondeur, inventaire, lanterne, espaces de coordonnées.
5. **Assets** — animations, feuilles de sprites, cartes Tiled, tilesets, inventaire, licences.
6. **Qualité & debug** — bugs connus, performance, tests, revue de code.
7. **Feuille de route** — priorités et corrections proposées.
8. **Guide d’utilisation** — prise en main, édition, raccourcis.
9. **Référence** — glossaire, tableaux récapitulatifs, liens.

---

## Ouvrir la carte

1. Ouvrir le dossier `mindmap/`.
2. Double-cliquer sur **`index.html`**.

La carte fonctionne directement en `file://`. Un navigateur récent est requis (Chrome, Edge, Firefox, Safari) pour `color-mix()`, `backdrop-filter` et les variables CSS.

> **Astuce :** le rendu est optimisé pour un écran large. En dessous de 900 px, le panneau de détail passe en plein écran et la barre supérieure se compacte.

---

## Navigation

### Souris

| Action | Effet |
|---|---|
| Clic sur une carte | Ouvre la fiche détaillée |
| Glisser dans le vide | Déplace la carte |
| Molette | Zoome autour du curseur |
| Double-clic sur une carte | Replie / déplie ses enfants |
| Chevron d’une carte | Replie / déplie ses enfants |
| Clic sur une image | Ouvre l’aperçu en grand |

### Clavier

| Touche | Action |
|---|---|
| `/` | Place le curseur dans la recherche |
| `↑` / `↓` | Nœud frère précédent / suivant |
| `←` / `→` | Replier / déplier le nœud sélectionné |
| `Entrée` | Ouvrir la fiche du nœud sélectionné |
| `Espace` | Replier / déplier le nœud sélectionné |
| `E` | Déplier le nœud sélectionné |
| `C` | Replier le nœud sélectionné |
| `F` ou `0` | Ajuster la vue à l’écran |
| `+` / `−` | Zoomer / dézoomer |
| `Échap` | Fermer la fiche, la recherche, la modale ou l’aperçu |
| `?` | Ouvrir l’aide |

### Recherche

La recherche indexe les titres, sous-titres, résumés, corps, tags, noms de méthodes, extraits de code et assets. Elle accepte plusieurs mots et affiche le chemin de chaque résultat.

- `↑` / `↓` parcourent les résultats ;
- `Entrée` ouvre le résultat sélectionné ;
- `Échap` ferme la liste.

### Profondeur

Le bouton **Niv. 1 / Niv. 2 / Niv. 3 / Tout** limite le nombre de niveaux affichés. Le choix est mémorisé dans le navigateur.

### Liens profonds

Chaque fiche possède un bouton **Copier le lien** qui produit une URL du type :

```text
index.html#node=modules-player
```

À l’ouverture, la carte déplie automatiquement le chemin jusqu’au nœud et ouvre sa fiche.

---

## Modifier le contenu

### Depuis l’interface

1. Cliquer sur une carte.
2. Cliquer sur **Modifier**.
3. Modifier le titre, le sous-titre, l’icône, l’accent, les tags, le résumé ou le corps HTML.
4. Cliquer sur **Enregistrer**.

Le panneau d’édition permet aussi de :

- **Ajouter un enfant** au nœud courant ;
- **Supprimer** le nœud et son sous-arbre ;
- éditer directement le JSON complet du nœud dans **Avancé**.

Les modifications sont immédiatement appliquées et conservées dans le `localStorage` du navigateur. Un point doré apparaît sur le bouton **Données** pour signaler des modifications locales.

> **Important :** le `localStorage` n’est pas un fichier. Pour conserver définitivement les changements, il faut les exporter vers `data.js` (voir plus bas).

### Depuis `data.js`

C’est la méthode recommandée pour une modification durable ou versionnée avec Git.

`data.js` contient une seule affectation :

```js
window.LUMEN_MINDMAP = {
  meta: { /* métadonnées */ },
  root: { /* nœud racine */ }
};
```

Après édition, recharger `index.html`. En cas d’erreur de syntaxe, la carte affiche « Impossible de charger la carte ».

**Règles de base :**

- garder des identifiants `id` **uniques** (lettres, chiffres, tirets) ;
- utiliser des chaînes avec apostrophes typographiques ou échapper les apostrophes droites ;
- le corps `body` accepte du HTML limité (voir plus bas) ;
- les extraits Python utilisent `\n` pour les retours à la ligne ;
- les chemins d’images sont relatifs au dossier `mindmap/`.

---

## Structure d’un nœud

```js
{
  id: 'player-update',
  title: 'Player.UpdatePlayer',
  subtitle: 'Entrées, collisions, animation',
  icon: 'gamepad',
  accent: 'teal',
  tags: ['Méthode', 'Update'],
  summary: 'Lit ZQSD, déplace le joueur par axe, met à jour la hitbox et la frame.',
  body: `<p>Texte explicatif en HTML.</p>`,
  method: {
    sig: 'Player.UpdatePlayer(self, dt, tmxData, collisions)',
    params: [
      ['dt', 'float', 'Temps écoulé en secondes.'],
      ['tmxData', 'TiledMap', 'Données de la carte.'],
      ['collisions', 'list[pygame.Rect]', 'Rectangles de collision.']
    ],
    returns: 'None — met à jour la position et l’animation.'
  },
  code: [
    {
      title: 'Déplacement par axe',
      lang: 'python',
      source: 'self.x += self.moveX\nself.y += self.moveY'
    }
  ],
  assets: [
    {
      src: 'previews/run_frames.png',
      caption: 'Les 10 cellules de la course.',
      wide: true
    }
  ],
  links: ['mechanics-movement', 'mechanics-collisions'],
  children: []
}
```

### Champs

| Champ | Type | Rôle |
|---|---|---|
| `id` | string | Identifiant unique, utilisé par les liens et le stockage local. |
| `title` | string | Titre affiché sur la carte et dans la fiche. |
| `subtitle` | string | Sous-titre court. |
| `kicker` | string | Surtitre, généralement réservé à la racine. |
| `icon` | string | Nom d’icône SVG interne. |
| `accent` | string | Couleur d’accent : `gold`, `amber`, `teal`, `violet`, `rose`, `sky`, `lime`, `orange`, `indigo`, `slate`, `red`, `green`. |
| `tags` | string[] | Étiquettes affichées dans la fiche. |
| `summary` | string | Résumé en texte brut. |
| `body` | string | Contenu HTML de la fiche. |
| `method` | object | Signature, paramètres et valeur de retour. |
| `code` | array | Blocs `{ title, lang, source }`. |
| `assets` | array | Images `{ src, caption, wide }`. |
| `links` | string[] | Identifiants de nœuds associés. |
| `children` | array | Sous-nœuds. |

### Icônes disponibles

`lantern`, `compass`, `folder`, `code`, `gamepad`, `image`, `database`, `terminal`, `wrench`, `rocket`, `book`, `map`, `user`, `camera`, `layers`, `box`, `flame`, `settings`, `film`, `scissors`, `clock`, `git`, `play`, `search`, `sun`, `moon`, `dot`, `sparkles`, `refresh`, `link`, `edit`, `fit`, `close`, `eye`, `check`, `warning`, `copy`.

Une icône inconnue retombe sur un point.

### HTML autorisé dans `body`

Le rendu supprime les balises `script`, `iframe`, `object`, `embed`, `link`, `meta`, `style` ainsi que tous les attributs `on*` et les URL `javascript:`. Le reste du HTML est conservé.

Classes utilitaires disponibles :

- `.callout.info`, `.callout.warn`, `.callout.danger`, `.callout.tip` — encadrés colorés ;
- `.table-wrap` — tableau responsive ;
- `.badge`, `.badge.gold` — étiquettes d’état ;
- `.tree` — arborescence monospace ;
- `.lead` — paragraphe d’introduction ;
- `.section-head`, `.eyebrow`, `.section-count` — en-têtes de section.

---

## Fichiers

```text
mindmap/
├─ index.html          structure de l’interface
├─ styles.css          design, thèmes, responsive, impression
├─ app.js              moteur de rendu, navigation, édition, import/export
├─ data.js             contenu complet de la carte
├─ README.md           ce fichier
└─ previews/           15 aperçus d’assets copiés depuis le projet
```

`previews/` rend la carte autonome : les images sont chargées en relatif et ne dépendent pas des dossiers `assets/` du jeu.

---

## Importer / exporter

Le bouton **Données** ouvre trois onglets.

### Éditeur JSON

Édite l’intégralité de `{ meta, root }`. Utile pour des modifications massives, des recherches/remplacements ou une revue avant export.

- **Appliquer** valide et recharge la carte ;
- **Copier** copie le JSON ;
- **Télécharger data.js** produit le fichier JavaScript prêt à remplacer `mindmap/data.js` ;
- **Réinitialiser** revient aux données du fichier `data.js` et efface les modifications locales.

### Importer / exporter

| Format | Usage |
|---|---|
| `data.js` | Fichier de données complet, à replacer dans `mindmap/`. |
| `JSON` | Sauvegarde brute, réimportable. |
| `Markdown` | Export lisible de toute la carte (titres, résumés, méthodes, code). |
| **Importer un fichier** | Accepte `.json`, `.js` et `.txt`. Le JSON est extrait même si le fichier contient `window.LUMEN_MINDMAP = …;`. |

Après un import, les données sont stockées localement et un toast confirme « Carte mise à jour ».

### À propos

Affiche les statistiques, la version, la source et l’état du stockage local.

---

## Thème et personnalisation

Le bouton soleil/lune bascule entre le thème sombre « carnet d’aventure » et le thème clair « papier ».

Les couleurs et la typographie sont centralisées en haut de `styles.css` :

```css
:root {
  --font-display: "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --font-ui: "Segoe UI", system-ui, sans-serif;
  --font-mono: "Cascadia Code", Consolas, monospace;

  --bg: #090d13;
  --gold: #e7b45c;
  --danger: #f2766b;
  --ok: #63d6a4;
}
```

Le thème clair est défini par `html[data-theme="light"]`. Pour changer l’accent global, modifier `--gold`. Les couleurs des branches (`teal`, `violet`, `sky`, etc.) sont définies dans l’objet `PALETTE` au début de `app.js`, et sélectionnées par le champ `accent` de chaque nœud dans `data.js`.

La feuille de style contient aussi un bloc `@media print` : l’impression produit une version lisible de la fiche ouverte.

---

## Dépannage

| Symptôme | Cause probable | Solution |
|---|---|---|
| « Impossible de charger la carte » | `data.js` absent, mal nommé ou syntaxiquement invalide | Vérifier qu’il est à côté de `index.html`, puis lancer `node --check data.js`. |
| Les images ne s’affichent pas | Dossier `previews/` déplacé ou chemin modifié | Conserver `previews/` à côté de `index.html`. |
| Les modifications ont disparu | `localStorage` effacé, navigation privée ou dossier déplacé | Réimporter la sauvegarde JSON ou réappliquer `data.js`. |
| Une ancienne version s’affiche | Données locales prioritaires sur `data.js` | **Données → Réinitialiser**, ou vider le stockage du site. |
| Le texte est illisible en clair | Ancien navigateur sans `color-mix()` | Mettre à jour le navigateur. |
| La carte paraît vide | Profondeur sur **Niv. 1** et branches repliées | Cliquer sur **Tout** ou déplier une branche. |

Le stockage local utilise deux clés :

- `lumen.mindmap.data.v1` — contenu modifié ;
- `lumen.mindmap.ui.v1` — thème, nœuds explorés, branches repliées, profondeur.

---

## Notes sur les assets

Les aperçus de `previews/` proviennent des packs utilisés par le jeu. Ils sont inclus uniquement pour la documentation visuelle du projet.

- **Forest Ground Lite** (`judgemon21`) : redistribution des fichiers et entraînement d’IA interdits.
- **Harvest Summer Free Version Pack** : usage non commercial, redistribution interdite.

La carte ne modifie pas ces licences. Si le projet est publié, remplacer les aperçus par des captures originales ou vérifier les autorisations.

---

## Crédits

- Projet et code source : **LUMEN**.
- Documentation : carte mentale générée à partir du code courant, le 1er décembre 2026.
- Stack documentée : Python 3.12.7, pygame 2.6.1, PyTMX 3.32, Tiled 1.12.2.
