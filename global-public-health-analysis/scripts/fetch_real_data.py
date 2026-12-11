"""Récupère les VRAIES données (API Banque mondiale, source des indicateurs OMS / Global Health Expenditure Database)
et écrit les 3 CSV au même schéma que le jeu simulé. Nécessite Internet : pip install requests pandas
Usage : python scripts/fetch_real_data.py
NB : les régions sont celles de la Banque mondiale ; adapter pour les régions OMS si besoin (API GHO : https://ghoapi.azureedge.net/api/).
"""
import requests, pandas as pd
IND={"HealthSpend_PerCapita_USD":"SH.XPD.CHEX.PC.CD","HealthSpend_PctGDP":"SH.XPD.CHEX.GD.ZS","LifeExpectancy":"SP.DYN.LE00.IN",
"AdultMortality_per1000":"SP.DYN.AMRT.MA","UnderFiveMortality_per1000":"SH.DYN.MORT","DTP3_Coverage_Pct":"SH.IMM.IDPT","Measles_Coverage_Pct":"SH.IMM.MEAS"}
def get(url):
    out,p=[],1
    while True:
        r=requests.get(url,params={"format":"json","per_page":20000,"page":p},timeout=60); r.raise_for_status(); j=r.json()
        out+=j[1]
        if p>=j[0]["pages"]: return out
        p+=1
meta=[c for c in get("https://api.worldbank.org/v2/country") if c["region"]["value"]!="Aggregates"]
dc=pd.DataFrame([{"CountryCode":c["id"],"Country":c["name"],"WHO_Region":c["region"]["value"],"Income_Group":c["incomeLevel"]["value"]} for c in meta])
fact=None
for col,code in IND.items():
    d=pd.DataFrame([{"CountryCode":x["countryiso3code"],"Year":int(x["date"]),col:x["value"]} for x in get(f"https://api.worldbank.org/v2/country/all/indicator/{code}?date=2000:2022") if x["value"] is not None])
    fact=d if fact is None else fact.merge(d,on=["CountryCode","Year"],how="outer")
fact=fact[fact.CountryCode.isin(dc.CountryCode)]
yr=pd.DataFrame({"Year":range(2000,2023)}); yr["Period"]=(yr.Year//5*5).astype(str)+"-"+(yr.Year//5*5+4).astype(str); yr["Decade"]=(yr.Year//10*10).astype(str)+"s"
dc.to_csv("data/dim_country.csv",index=False,encoding="utf-8-sig"); yr.to_csv("data/dim_year.csv",index=False); fact.to_csv("data/fact_health_indicators.csv",index=False)
print(len(dc),"pays,",len(fact),"lignes")
