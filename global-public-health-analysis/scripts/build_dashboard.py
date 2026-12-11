"""Construit dashboard/index.html (autonome, filtres région + période) à partir des CSV."""
import pandas as pd, json
f=pd.read_csv("data/fact_health_indicators.csv"); d=pd.read_csv("data/dim_country.csv")
m=f.merge(d,on="CountryCode")
cols=["HealthSpend_PerCapita_USD","HealthSpend_PctGDP","LifeExpectancy","AdultMortality_per1000","UnderFiveMortality_per1000","DTP3_Coverage_Pct","Measles_Coverage_Pct"]
m=m.where(m.notna(),None)
rows=[[r.Country,r.WHO_Region,int(r.Year)]+[None if pd.isna(getattr(r,c)) else float(getattr(r,c)) for c in cols] for r in m.itertuples()]
html=open("dashboard/template.html",encoding="utf-8").read().replace("__DATA__",json.dumps(rows,separators=(",",":")))
open("dashboard/index.html","w",encoding="utf-8").write(html); print("ok",len(rows))
