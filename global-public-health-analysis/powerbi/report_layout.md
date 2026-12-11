# Construction du rapport Power BI 

**Prérequis** : Power BI Desktop. Affichage > Thèmes > Parcourir les thèmes > `powerbi/theme.json`.

## Page 1 — « Vue d'ensemble »
| Zone | Visuel | Champs |
|---|---|---|
| Haut-gauche | **Segments** (liste déroulante) | `dim_country[WHO_Region]`, `dim_country[Income_Group]` |
| Haut-centre | **Segment curseur** (Entre) | `dim_year[Year]` (période) |
| Rangée KPI | 6 × **Carte** | `Avg Life Expectancy`, `Avg Health Spend per Capita`, `Avg Health Spend % GDP`, `Avg Under5 Mortality`, `Avg DTP3 Coverage`, `Avg Measles Coverage` |
| Milieu-gauche | **Graphique en courbes** | Axe `dim_year[Year]` · Légende `WHO_Region` · Valeurs `Avg Life Expectancy` |
| Milieu-droite | **Nuage de points** | X `Avg Health Spend per Capita` (échelle log) · Y `Avg Life Expectancy` · Détails `dim_country[Country]` · Couleur `WHO_Region` |
| Bas-gauche | **Histogramme groupé** | Axe `Country` · Valeurs `Avg Life Expectancy` · Filtre Top N = 10 |
| Bas-droite | **Carte** (filled map) | Emplacement `Country` · Saturation `Avg Life Expectancy` |

## Page 2 — « Mortalité & Vaccination »
Courbes `Avg Under5 Mortality` et `Avg Adult Mortality` par région ; courbes `Avg DTP3 Coverage` + `Avg Measles Coverage` ; jauge `% Countries ≥ 90% DTP3` (cible 100 %) ; matrice Pays × Année avec mise en forme conditionnelle.

## Page 3 — « Dépenses & Efficience »
Nuage `Avg Health Spend % GDP` vs `Avg Life Expectancy` (taille = `Avg Under5 Mortality`) ; tableau pays (`Country Rank (Life Exp.)`, `Spending Efficiency`, `Gap vs Global (years)` avec icônes) ; **Infobulle de rapport** avec courbe d'évolution du pays.

## Interactions & finitions
- Synchroniser les segments sur toutes les pages (Affichage > Synchroniser les segments).
- Titres dynamiques : mesures `Title Period` / `Title Region`.
- Signets « Afrique », « Europe » + boutons de navigation ; exploration (drill-through) page « Détail pays ».
- Fichier > Enregistrer sous `GlobalPublicHealth.pbix` → à placer dans `powerbi/` avant de commit (retirer l'extension du .gitignore si voulu).
