# 🌍 Global Public Health Analysis
**Business Intelligence · Power BI** — comparer les systèmes de santé et appuyer la prise de décision.

![Aperçu](docs/screenshots/dashboard_overview.png)

## Le besoin
Comparer les systèmes de santé de **150+ pays** et éclairer les décisions : *la dépense de santé se traduit-elle en meilleurs résultats ?*

## Mon approche
Dashboard croisant **dépenses de santé** et **indicateurs OMS** : espérance de vie, mortalité (adulte, <5 ans), couverture vaccinale (DTP3, rougeole), avec **filtres par période et par région**.

| 177 pays | 23 ans (2000-2022) | 6 régions OMS | 7 indicateurs |
|---|---|---|---|

## Contenu du projet
```
data/        dim_country.csv · dim_year.csv · fact_health_indicators.csv (schéma en étoile)
dashboard/   index.html  ← dashboard interactif autonome (ouvrir dans le navigateur)
powerbi/     measures.dax · power_query.m · theme.json · data_model.md · report_layout.md
scripts/     generate_sample_data.py · fetch_real_data.py · build_dashboard.py · make_screenshots.py
docs/        screenshots/
```

## Démarrage rapide
```bash
pip install -r requirements.txt
python scripts/generate_sample_data.py   # (re)génère les données
python scripts/build_dashboard.py        # reconstruit dashboard/index.html
```
Ouvrir `dashboard/index.html` (VS Code : extension *Live Server*) → filtres région + période, KPI, nuage dépense/espérance de vie, top/bottom 10, vaccination, mortalité.

## Version Power BI
1. Power BI Desktop → importer les 3 CSV (ou coller `powerbi/power_query.m`, paramètre `DataFolder`).
2. Créer les relations selon `powerbi/data_model.md`.
3. Coller les mesures de `powerbi/measures.dax`, appliquer `powerbi/theme.json`.
4. Monter les visuels en suivant `powerbi/report_layout.md`, enregistrer le `.pbix`.

## ⚠️ Données
Le jeu fourni est **simulé** (réaliste mais non officiel) pour que le projet fonctionne immédiatement. Pour les **données réelles** : `python scripts/fetch_real_data.py` (API Banque mondiale / indicateurs OMS, même schéma) puis relancer `build_dashboard.py` et actualiser Power BI. Ne publiez pas les chiffres simulés comme des résultats réels.

## Principaux enseignements (données simulées)
- Forte relation concave dépense/habitant ↔ espérance de vie : les premiers dollars investis rapportent le plus.
- L'écart d'espérance de vie entre régions reste >15 ans ; l'Afrique progresse le plus vite.
- Net recul vaccinal en 2020-2021 (COVID), rattrapage en 2022.

## Stack
Power BI · DAX · Power Query (M) · Python (pandas, matplotlib) · HTML/SVG/JS · Git
