// ===== Power Query (M) — Accueil > Obtenir les données > Requête vide > Éditeur avancé =====
// 1) Créer un paramètre texte "DataFolder" = chemin absolu du dossier /data (ex. C:\Users\moi\global-public-health-analysis\data)

// ---- dim_country ----
let
    Source = Csv.Document(File.Contents(DataFolder & "\dim_country.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"CountryCode", type text}, {"Country", type text}, {"WHO_Region", type text}, {"Income_Group", type text}}),
    Trim = Table.TransformColumns(Types, {{"Country", Text.Trim, type text}})
in Trim

// ---- dim_year ----
let
    Source = Csv.Document(File.Contents(DataFolder & "\dim_year.csv"), [Delimiter=",", Encoding=65001]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"Year", Int64.Type}, {"Period", type text}, {"Decade", type text}})
in Types

// ---- fact_health_indicators ----
let
    Source = Csv.Document(File.Contents(DataFolder & "\fact_health_indicators.csv"), [Delimiter=",", Encoding=65001]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"CountryCode", type text}, {"Year", Int64.Type},
        {"HealthSpend_PerCapita_USD", type number}, {"HealthSpend_PctGDP", type number},
        {"LifeExpectancy", type number}, {"AdultMortality_per1000", type number},
        {"UnderFiveMortality_per1000", type number}, {"DTP3_Coverage_Pct", type number},
        {"Measles_Coverage_Pct", type number}}, "en-US"),
    Dedup = Table.Distinct(Types, {"CountryCode", "Year"})
in Dedup
