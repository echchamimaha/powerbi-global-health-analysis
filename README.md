<div align="center">

# 🌍 Global Public Health Analysis

### Comparer les systèmes de santé de 150+ pays pour éclairer la décision publique

**Business Intelligence · Power BI · DAX · Power Query · Python**

![Power BI](https://img.shields.io/badge/Power%20BI-DAX%20%2B%20M-F2C811?logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pays](https://img.shields.io/badge/pays-177-0F6E8C)
![Période](https://img.shields.io/badge/période-2000--2022-0F6E8C)
![Licence](https://img.shields.io/badge/licence-MIT-green)

![Aperçu du dashboard](docs/screenshots/dashboard_overview.png)

</div>

>  **Transparence sur les données** — Le jeu de données fourni est **simulé** (réaliste, mais non officiel) afin que le projet soit exécutable immédiatement et sans dépendance externe. Les chiffres cités dans ce README proviennent de ce jeu simulé et **ne doivent pas être présentés comme des résultats officiels**. Un script permet de basculer en un clic vers les données réelles (voir [Passer aux données réelles](#-passer-aux-données-réelles)).

---

##  Sommaire

1. [Le besoin](#-le-besoin)
2. [Mon approche](#-mon-approche)
3. [Aperçu du dashboard](#-aperçu-du-dashboard)
4. [Principaux enseignements](#-principaux-enseignements)
5. [Architecture & pipeline](#-architecture--pipeline)
6. [Modèle de données](#-modèle-de-données)
7. [Dictionnaire des indicateurs](#-dictionnaire-des-indicateurs)
8. [Mesures DAX](#-mesures-dax)
9. [Structure du projet](#-structure-du-projet)
10. [Démarrage rapide](#-démarrage-rapide)
11. [Construire le rapport Power BI](#-construire-le-rapport-power-bi)
12. [Passer aux données réelles](#-passer-aux-données-réelles)
13. [Limites & pistes d'amélioration](#-limites--pistes-damélioration)
14. [Compétences démontrées](#-compétences-démontrées)

---

##  Le besoin

Les décideurs en santé publique (ministères, ONG, bailleurs, consultants) doivent répondre à des questions concrètes :

- **Où** les systèmes de santé obtiennent-ils les meilleurs résultats ?
- **L'argent dépensé** se traduit-il réellement en années de vie gagnées ?
- **Quelles régions** sont en retard sur la mortalité infantile ou la vaccination ?
- **Comment** les écarts évoluent-ils dans le temps, et que s'est-il passé pendant la crise COVID-19 ?

Les données existent (OMS, Banque mondiale) mais sont dispersées en dizaines de tableaux difficiles à croiser. Il manque **un outil unique, interactif et lisible** pour comparer les pays et appuyer la prise de décision.

##  Mon approche

J'ai conçu un **tableau de bord décisionnel** qui croise les **dépenses de santé** avec les **indicateurs de santé de l'OMS** sur plus de **150 pays** :

| Dimension | Indicateurs |
|---|---|
|  **Financement** | Dépense de santé par habitant (USD) · Dépense de santé en % du PIB |
|  **Résultats de santé** | Espérance de vie · Mortalité adulte · Mortalité des moins de 5 ans |
|  **Prévention** | Couverture vaccinale DTP3 · Couverture vaccinale rougeole |
|  **Filtres** | Période (2000-2022) · Région OMS · Groupe de revenu |

La démarche suit un cycle BI complet : **collecte → nettoyage (Power Query) → modélisation en étoile → mesures DAX → visualisation → recommandations**.

##  Aperçu du dashboard

Le dossier `dashboard/` contient une **version web autonome et interactive** (aucune installation, un simple double-clic sur `index.html`) :

- **6 KPI** avec variation depuis l'année de début de période
- **Courbes** d'espérance de vie et de mortalité infantile par région
- **Nuage de points** dépense/habitant (échelle logarithmique) vs espérance de vie, un point par pays
- **Top 10 / Bottom 10** des pays
- **Couverture vaccinale** DTP3 et rougeole dans le temps
- **Dépense en % du PIB** par région
- **Filtres** région et période qui recalculent tous les visuels

La version **Power BI** reprend ces vues et les enrichit (carte choroplèthe, drill-through par pays, infobulles de rapport, signets, synchronisation des segments).

##  Principaux enseignements

> Chiffres calculés sur le jeu **simulé** inclus dans ce dépôt (177 pays, 2000-2022).

| # | Constat | Chiffre clé |
|---|---|---|
| 1 | **L'espérance de vie progresse partout, mais lentement** | 66,0 ans (2000) → **69,0 ans** (2022) |
| 2 | **La mortalité des moins de 5 ans recule fortement** | 49,9 ‰ → **35,7 ‰** (≈ −28 %) |
| 3 | **Les écarts entre régions restent immenses** | **15,5 ans** d'écart entre l'Europe (75,8) et l'Afrique (60,3) en 2022 |
| 4 | **Les régions en retard rattrapent plus vite** | Gain 2000-2022 : Afrique **+4,3 ans**, Asie du Sud-Est **+4,2**, Europe +1,4 |
| 5 | **La dépense est très fortement liée aux résultats** | Corrélation de **0,95** entre log(dépense/hab.) et espérance de vie |
| 6 | **Rendements décroissants de la dépense** | Quartile le moins dépensier : ~61 $/hab. → 58,5 ans · Quartile le plus dépensier : ~7 450 $/hab. → 77,2 ans |
| 7 | **Les premiers dollars sont les plus rentables** | Mortalité <5 ans : 73,1 ‰ (Q1) → 35,0 ‰ (Q2) alors que la dépense ×3,6 ; elle n'est plus que 14,4 ‰ en Q4 |
| 8 | **Choc vaccinal COVID-19** | DTP3 moyen : 83,4 % (2019) → **80,5 % (2021)** → 84,1 % (2022) |
| 9 | **L'objectif de 90 % de couverture reste lointain** | Part des pays ≥ 90 % DTP3 : 23 % (2000) → **32 % (2022)** |

###  Recommandations décisionnelles (illustratives)

1. **Prioriser le financement des systèmes les plus sous-dotés** : le gain marginal par dollar y est maximal.
2. **Cibler les régions à fort retard** (Afrique, Asie du Sud-Est) sur la mortalité infantile.
3. **Renforcer le suivi vaccinal** et mettre en place des campagnes de rattrapage après les chocs sanitaires.
4. **Comparer les pays à dépense équivalente** (indicateur *Spending Efficiency*) pour identifier les bonnes pratiques à transférer.

##  Architecture & pipeline

```mermaid
flowchart LR
    A[Sources<br/>OMS · Banque mondiale] -->|fetch_real_data.py| C[(CSV<br/>schéma en étoile)]
    B[Données simulées<br/>generate_sample_data.py] --> C
    C --> D[Power Query<br/>typage · nettoyage · dédoublonnage]
    D --> E[Modèle Power BI<br/>relations 1→*]
    E --> F[Mesures DAX]
    F --> G[Rapport Power BI<br/>3 pages]
    C --> H[build_dashboard.py]
    H --> I[dashboard/index.html<br/>version web autonome]
```

##  Modèle de données

Schéma en **étoile** : une table de faits, deux dimensions.

```
dim_country (1) ──────< (*) fact_health_indicators (*) >────── (1) dim_year
 CountryCode  PK          CountryCode  FK                       Year    PK
 Country                  Year         FK                       Period  (tranches de 5 ans)
 WHO_Region               + 7 indicateurs                       Decade
 Income_Group
```

- **Relations** : `dim_country[CountryCode] 1→* fact[CountryCode]` et `dim_year[Year] 1→* fact[Year]`, filtrage croisé unidirectionnel.
- **Volumétrie** : 177 pays × 23 années = **4 071 lignes** de faits, **0 valeur manquante** dans le jeu simulé.
- **Répartition par groupe de revenu** : 49 High · 33 Upper-middle · 61 Lower-middle · 34 Low.

Détail complet : [`powerbi/data_model.md`](powerbi/data_model.md).

##  Dictionnaire des indicateurs

| Colonne | Table | Description | Unité |
|---|---|---|---|
| `CountryCode` | dim_country / fact | Code ISO-3 du pays | texte |
| `Country` | dim_country | Nom du pays | texte |
| `WHO_Region` | dim_country | Région OMS (AFR, AMR, SEAR, EUR, EMR, WPR) | texte |
| `Income_Group` | dim_country | Groupe de revenu | texte |
| `Year` | dim_year / fact | Année | entier |
| `Period` / `Decade` | dim_year | Regroupements temporels | texte |
| `HealthSpend_PerCapita_USD` | fact | Dépense de santé par habitant | USD |
| `HealthSpend_PctGDP` | fact | Dépense de santé rapportée au PIB | % |
| `LifeExpectancy` | fact | Espérance de vie à la naissance | années |
| `AdultMortality_per1000` | fact | Probabilité de décès entre 15 et 60 ans | ‰ |
| `UnderFiveMortality_per1000` | fact | Décès avant 5 ans pour 1 000 naissances vivantes | ‰ |
| `DTP3_Coverage_Pct` | fact | Couverture vaccinale DTP3 | % |
| `Measles_Coverage_Pct` | fact | Couverture vaccinale rougeole | % |

##  Mesures DAX

Le fichier [`powerbi/measures.dax`](powerbi/measures.dax) contient une vingtaine de mesures, organisées par usage :

| Famille | Exemples |
|---|---|
| **Agrégats de base** | `Avg Life Expectancy`, `Avg Health Spend per Capita`, `Avg Under5 Mortality`, `Avg DTP3 Coverage`, `Nb Countries` |
| **Intelligence temporelle** | `Life Expectancy (End Year)`, `Life Expectancy Gain`, `YoY Life Expectancy`, `Under5 Mortality Change %` |
| **Benchmark** | `Global Avg Life Expectancy`, `Gap vs Global (years)` (via `ALL`) |
| **Efficience** | `Spending Efficiency` = espérance de vie ÷ log₁₀(dépense/hab.) |
| **Classement** | `Country Rank (Life Exp.)` (`RANKX` + `ALLSELECTED`) |
| **Objectifs OMS** | `Countries ≥ 90% DTP3`, `% Countries ≥ 90% DTP3` |
| **UX dynamique** | `Title Period`, `Title Region`, `Color Life Exp` (mise en forme conditionnelle) |

##  Structure du projet

```
global-public-health-analysis/
├──  dashboard/
│   ├── index.html                  # Dashboard interactif autonome
│   └── template.html               # Gabarit (sans données)
├──  data/
│   ├── dim_country.csv             # 177 pays · région · groupe de revenu
│   ├── dim_year.csv                # 2000-2022 · période · décennie
│   └── fact_health_indicators.csv  # 4 071 lignes · 7 indicateurs
├──  powerbi/
│   ├── power_query.m               # Requêtes M (import, typage, dédoublonnage)
│   ├── measures.dax                # Mesures DAX
│   ├── theme.json                  # Thème Power BI (palette, typo, cartes)
│   ├── data_model.md               # Schéma & relations
│   └── report_layout.md            # Plan page par page, champs de chaque visuel
├──  scripts/
│   ├── generate_sample_data.py     # Génère le jeu simulé (graine fixe = reproductible)
│   ├── fetch_real_data.py          # Récupère les données réelles (API Banque mondiale)
│   ├── build_dashboard.py          # Injecte les données dans le dashboard
│   └── make_screenshots.py         # Génère l'aperçu PNG
├── docs/screenshots/
├── Makefile · requirements.txt · .gitignore · LICENSE
└── README.md
```

## Démarrage rapide

**Option 1 — Voir le résultat immédiatement**

```bash
# Ouvrir dashboard/index.html dans le navigateur
# ou dans VS Code : clic droit > « Open with Live Server »
```

**Option 2 — Reproduire tout le pipeline**

```bash
git clone https://github.com/<votre-compte>/global-public-health-analysis.git
cd global-public-health-analysis
python -m venv .venv && source .venv/bin/activate    # Windows : .venv\Scripts\activate
pip install -r requirements.txt

python scripts/generate_sample_data.py   # 1. données
python scripts/build_dashboard.py        # 2. dashboard web
python scripts/make_screenshots.py       # 3. aperçu PNG
# ou simplement : make all
```

##  Construire le rapport Power BI

1. **Importer** : Power BI Desktop → *Obtenir les données* → les 3 CSV du dossier `data/`, ou coller `powerbi/power_query.m` (paramètre `DataFolder` = chemin du dossier `data`).
2. **Modéliser** : créer les relations décrites dans `powerbi/data_model.md`, trier `Period` par `Year`, masquer les clés.
3. **Calculer** : créer une table `_Measures` et coller `powerbi/measures.dax`.
4. **Styliser** : *Affichage → Thèmes → Parcourir* → `powerbi/theme.json`.
5. **Composer** : suivre `powerbi/report_layout.md` (3 pages : *Vue d'ensemble*, *Mortalité & Vaccination*, *Dépenses & Efficience*).
6. **Finaliser** : synchroniser les segments, ajouter signets et drill-through, enregistrer le `.pbix` dans `powerbi/`.

##  Passer aux données réelles

```bash
python scripts/fetch_real_data.py     # écrase data/*.csv avec les données de l'API Banque mondiale
python scripts/build_dashboard.py     # reconstruit le dashboard
# puis dans Power BI : Accueil > Actualiser
```

Le schéma des CSV est identique : **aucune modification** du modèle, du DAX ou des visuels n'est nécessaire. Notes : les régions de ce script sont celles de la Banque mondiale (à remapper vers les régions OMS si besoin), et certains indicateurs peuvent comporter des valeurs manquantes, à traiter dans Power Query.

## ⚖️ Limites & pistes d'amélioration

**Limites**
- Données **simulées** par défaut : les conclusions sont démonstratives.
- Les moyennes par région sont **non pondérées** par la population (un petit pays pèse autant qu'un grand).
- **Corrélation ≠ causalité** : la dépense n'explique pas seule l'espérance de vie (revenu, éducation, environnement, conflits…).

**Pistes**
- Pondération par la population · analyse par groupe de revenu
- Indicateurs supplémentaires : mortalité maternelle, prévalence VIH/tuberculose, nombre de médecins pour 1 000 hab.
- Modèle de régression / clustering de pays (K-means) pour regrouper les systèmes de santé similaires
- Publication sur Power BI Service avec actualisation planifiée et Row-Level Security
- Intégration continue (GitHub Actions) pour régénérer le dashboard

##  Compétences démontrées

| Domaine | Détails |
|---|---|
| **Business Intelligence** | Cadrage du besoin, choix d'indicateurs, storytelling décisionnel |
| **Power BI** | Modèle en étoile, thème personnalisé, visuels interactifs, drill-through, signets |
| **DAX** | `CALCULATE`, `ALL`, `RANKX`, `DIVIDE`, intelligence temporelle, titres et couleurs dynamiques |
| **Power Query (M)** | Import CSV, typage, nettoyage, dédoublonnage, paramétrage |
| **Python** | pandas, numpy, matplotlib, appels d'API REST, génération de données reproductible |
| **Data viz / Front** | SVG et JavaScript natifs, design responsive, mode sombre |
| **Bonnes pratiques** | Structure de dépôt claire, `Makefile`, documentation, transparence sur les données |

---

<div align="center">

**📬 Contact** · [LinkedIn](https://www.linkedin.com/in/votre-profil) · [GitHub](https://github.com/votre-compte) · votre.email@exemple.com

*Si ce projet vous est utile, n'hésitez pas à lui laisser une ⭐*

Licence MIT

</div>
