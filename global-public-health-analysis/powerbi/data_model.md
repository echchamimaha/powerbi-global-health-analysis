# Modèle de données (schéma en étoile)

```
dim_country (1) ──< (*) fact_health_indicators (*) >── (1) dim_year
   CountryCode  PK        CountryCode FK, Year FK          Year PK
   Country                HealthSpend_PerCapita_USD        Period (5 ans)
   WHO_Region             HealthSpend_PctGDP               Decade
   Income_Group           LifeExpectancy
                          AdultMortality_per1000
                          UnderFiveMortality_per1000
                          DTP3_Coverage_Pct, Measles_Coverage_Pct
```
Relations : `dim_country[CountryCode] 1→* fact[CountryCode]`, `dim_year[Year] 1→* fact[Year]` — filtre croisé : unique.
Marquer `dim_year` comme table de dates n'est pas nécessaire (année entière). Trier `Period` par `Year`.
Masquer les colonnes de clés dans la vue Rapport. Créer la table `_Measures` pour les mesures DAX.
