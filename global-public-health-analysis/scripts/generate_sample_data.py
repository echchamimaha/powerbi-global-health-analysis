"""Génère un jeu de données SIMULÉ (réaliste, mais NON officiel) : 177 pays x 2000-2022.
Schéma identique à scripts/fetch_real_data.py -> on peut remplacer les CSV par les vraies données OMS / Banque mondiale.
Usage : python scripts/generate_sample_data.py
"""
import numpy as np, pandas as pd, os
rng = np.random.default_rng(42)
R = {
"AFR": "DZA Algeria|AGO Angola|BEN Benin|BWA Botswana|BFA Burkina Faso|BDI Burundi|CMR Cameroon|CPV Cabo Verde|CAF Central African Republic|TCD Chad|COM Comoros|COG Congo|CIV Côte d'Ivoire|COD DR Congo|GNQ Equatorial Guinea|ERI Eritrea|SWZ Eswatini|ETH Ethiopia|GAB Gabon|GMB Gambia|GHA Ghana|GIN Guinea|GNB Guinea-Bissau|KEN Kenya|LSO Lesotho|LBR Liberia|MDG Madagascar|MWI Malawi|MLI Mali|MRT Mauritania|MUS Mauritius|MOZ Mozambique|NAM Namibia|NER Niger|NGA Nigeria|RWA Rwanda|STP Sao Tome and Principe|SEN Senegal|SYC Seychelles|SLE Sierra Leone|ZAF South Africa|SSD South Sudan|TGO Togo|UGA Uganda|TZA Tanzania|ZMB Zambia|ZWE Zimbabwe",
"AMR": "ARG Argentina|BHS Bahamas|BRB Barbados|BLZ Belize|BOL Bolivia|BRA Brazil|CAN Canada|CHL Chile|COL Colombia|CRI Costa Rica|CUB Cuba|DOM Dominican Republic|ECU Ecuador|SLV El Salvador|GTM Guatemala|GUY Guyana|HTI Haiti|HND Honduras|JAM Jamaica|MEX Mexico|NIC Nicaragua|PAN Panama|PRY Paraguay|PER Peru|SUR Suriname|TTO Trinidad and Tobago|USA United States|URY Uruguay|VEN Venezuela",
"SEAR": "BGD Bangladesh|BTN Bhutan|IND India|IDN Indonesia|MDV Maldives|MMR Myanmar|NPL Nepal|LKA Sri Lanka|THA Thailand|TLS Timor-Leste",
"EUR": "ALB Albania|ARM Armenia|AUT Austria|AZE Azerbaijan|BLR Belarus|BEL Belgium|BIH Bosnia and Herzegovina|BGR Bulgaria|HRV Croatia|CYP Cyprus|CZE Czechia|DNK Denmark|EST Estonia|FIN Finland|FRA France|GEO Georgia|DEU Germany|GRC Greece|HUN Hungary|ISL Iceland|IRL Ireland|ISR Israel|ITA Italy|KAZ Kazakhstan|KGZ Kyrgyzstan|LVA Latvia|LTU Lithuania|LUX Luxembourg|MLT Malta|MDA Moldova|MNE Montenegro|NLD Netherlands|MKD North Macedonia|NOR Norway|POL Poland|PRT Portugal|ROU Romania|RUS Russia|SRB Serbia|SVK Slovakia|SVN Slovenia|ESP Spain|SWE Sweden|CHE Switzerland|TJK Tajikistan|TUR Türkiye|TKM Turkmenistan|UKR Ukraine|GBR United Kingdom|UZB Uzbekistan",
"EMR": "AFG Afghanistan|BHR Bahrain|DJI Djibouti|EGY Egypt|IRN Iran|IRQ Iraq|JOR Jordan|KWT Kuwait|LBN Lebanon|LBY Libya|MAR Morocco|OMN Oman|PAK Pakistan|QAT Qatar|SAU Saudi Arabia|SOM Somalia|SDN Sudan|SYR Syria|TUN Tunisia|ARE United Arab Emirates|YEM Yemen",
"WPR": "AUS Australia|BRN Brunei|KHM Cambodia|CHN China|FJI Fiji|JPN Japan|KIR Kiribati|LAO Laos|MYS Malaysia|MNG Mongolia|NZL New Zealand|PNG Papua New Guinea|PHL Philippines|KOR South Korea|SGP Singapore|SLB Solomon Islands|VNM Viet Nam|WSM Samoa|TON Tonga|VUT Vanuatu"}
mu = {"AFR":-1.0,"AMR":0.5,"SEAR":-0.3,"EUR":1.2,"EMR":0.0,"WPR":0.2}
boost = {k:1.6 for k in "USA CAN AUS JPN KOR SGP NZL CHE NOR LUX DNK SWE DEU FRA NLD AUT BEL FIN ISL IRL GBR ITA ESP ISR QAT ARE KWT SAU BRN".split()}
boost.update({k:-1.0 for k in "SOM SSD CAF BDI NER TCD COD MOZ MDG LBR SLE MWI AFG YEM ERI".split()})
rows=[]
for reg,s in R.items():
    for it in s.split("|"):
        iso,name=it.split(" ",1); rows.append((iso,name,reg))
dc=pd.DataFrame(rows,columns=["CountryCode","Country","WHO_Region"])
dc["_d"]=[mu[r]+rng.normal(0,0.75)+boost.get(c,0) for c,r in zip(dc.CountryCode,dc.WHO_Region)]
dc["Income_Group"]=pd.cut(dc["_d"],[-9,-0.9,0.3,1.3,9],labels=["Low income","Lower-middle income","Upper-middle income","High income"]).astype(str)
sig=lambda x:1/(1+np.exp(-x))
f=[]
for _,c in dc.iterrows():
    off=rng.normal(0,1.8); vo=rng.normal(0,5)
    for y in range(2000,2023):
        t=y-2000
        lnpc=5.2+1.35*c._d+0.025*t+rng.normal(0,0.04)
        pc=np.exp(lnpc)
        gdp=np.clip(3.0+1.1*c._d+0.03*t+rng.normal(0,0.25)+(5 if c.CountryCode=="USA" else 0),1.8,17.5)
        s=sig(0.9*(lnpc-5.0))
        le=48+31*s+0.12*t*(1-s)+off
        le+= {2020:-1.0,2021:-1.4,2022:-0.4}.get(y,0)*(0.5+0.5*s)
        le=float(np.clip(le+rng.normal(0,0.25),44,85.5))
        am=700*np.exp(-0.075*(le-45))*rng.normal(1,0.03)
        u5=220*np.exp(-0.085*(le-45))*rng.normal(1,0.05)
        dtp=0.55+0.40*s+0.004*t*(1-s)
        dtp=100*dtp+vo+(-3.5 if y in (2020,2021) else 0)
        mea=dtp-4+rng.normal(0,2)
        f.append((c.CountryCode,y,round(pc,1),round(gdp,2),round(le,1),round(am,0),round(u5,1),round(np.clip(dtp,25,99),0),round(np.clip(mea,20,99),0)))
fact=pd.DataFrame(f,columns=["CountryCode","Year","HealthSpend_PerCapita_USD","HealthSpend_PctGDP","LifeExpectancy","AdultMortality_per1000","UnderFiveMortality_per1000","DTP3_Coverage_Pct","Measles_Coverage_Pct"])
yr=pd.DataFrame({"Year":range(2000,2023)}); yr["Period"]=(yr.Year//5*5).astype(str)+"-"+(yr.Year//5*5+4).astype(str); yr["Decade"]=(yr.Year//10*10).astype(str)+"s"
os.makedirs("data",exist_ok=True)
dc.drop(columns="_d").to_csv("data/dim_country.csv",index=False,encoding="utf-8-sig")
yr.to_csv("data/dim_year.csv",index=False); fact.to_csv("data/fact_health_indicators.csv",index=False)
print(len(dc),"pays,",len(fact),"lignes")
