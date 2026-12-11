"""Génère docs/screenshots/*.png (aperçu du dashboard) avec matplotlib."""
import pandas as pd, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f=pd.read_csv("data/fact_health_indicators.csv"); d=pd.read_csv("data/dim_country.csv"); m=f.merge(d)
C={"AFR":"#e8833a","AMR":"#0f6e8c","SEAR":"#8e5ea2","EUR":"#3ba776","EMR":"#d64550","WPR":"#e0b000"}
plt.rcParams.update({"font.family":"DejaVu Sans","axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.alpha":.25})
fig=plt.figure(figsize=(16,10),facecolor="#f4f6f9"); fig.suptitle("Global Public Health Analysis — 177 pays · 2000-2022 (données simulées)",fontsize=18,fontweight="bold",x=.03,ha="left",color="#0b4a63")
e=m[m.Year==2022]; s=m[m.Year==2000]
k=[("Espérance de vie",f"{e.LifeExpectancy.mean():.1f} ans",e.LifeExpectancy.mean()-s.LifeExpectancy.mean()),("Dépense / hab.",f"{e.HealthSpend_PerCapita_USD.mean():,.0f} $",0),("Dépense (% PIB)",f"{e.HealthSpend_PctGDP.mean():.1f} %",0),("Mortalité <5 ans",f"{e.UnderFiveMortality_per1000.mean():.1f} ‰",0),("DTP3",f"{e.DTP3_Coverage_Pct.mean():.0f} %",0),("Rougeole",f"{e.Measles_Coverage_Pct.mean():.0f} %",0)]
for i,(l,v,_) in enumerate(k):
    a=fig.add_axes([.03+i*.16,.84,.145,.09],facecolor="white");a.set_xticks([]);a.set_yticks([]);a.grid(False)
    a.text(.05,.68,l,fontsize=10,color="#6b7a8c",transform=a.transAxes);a.text(.05,.18,v,fontsize=20,fontweight="bold",color="#0f6e8c",transform=a.transAxes)
a=fig.add_axes([.05,.47,.42,.30]);[a.plot(g.Year,g.LifeExpectancy,color=C[r],lw=2.2,label=r) for r,g in m.groupby(["WHO_Region","Year"]).LifeExpectancy.mean().reset_index().groupby("WHO_Region")]
a.set_title("Espérance de vie par région",loc="left",fontweight="bold");a.legend(ncol=3,frameon=False,fontsize=9)
a=fig.add_axes([.55,.47,.42,.30]);a.scatter(e.HealthSpend_PerCapita_USD,e.LifeExpectancy,c=e.WHO_Region.map(C),s=28,alpha=.75);a.set_xscale("log");a.set_title("Dépense/hab. (USD, log) vs espérance de vie — 2022",loc="left",fontweight="bold")
a=fig.add_axes([.05,.07,.28,.30]);g=m.groupby("Year")[["DTP3_Coverage_Pct","Measles_Coverage_Pct"]].mean();a.plot(g.index,g.DTP3_Coverage_Pct,color="#0f6e8c",lw=2.2,label="DTP3");a.plot(g.index,g.Measles_Coverage_Pct,color="#e8833a",lw=2.2,label="Rougeole");a.legend(frameon=False);a.set_title("Couverture vaccinale (%)",loc="left",fontweight="bold")
a=fig.add_axes([.38,.07,.28,.30]);u=m.groupby(["WHO_Region","Year"]).UnderFiveMortality_per1000.mean().reset_index();[a.plot(g.Year,g.UnderFiveMortality_per1000,color=C[r],lw=2) for r,g in u.groupby("WHO_Region")];a.set_title("Mortalité <5 ans (‰)",loc="left",fontweight="bold")
a=fig.add_axes([.74,.07,.23,.30]);t=e.sort_values("LifeExpectancy");t=pd.concat([t.head(7),t.tail(7)]);a.barh(t.Country,t.LifeExpectancy,color=["#d64550"]*7+["#0f6e8c"]*7);a.set_xlim(40,90);a.set_title("Top / Bottom 7 — 2022",loc="left",fontweight="bold");a.tick_params(labelsize=8)
fig.savefig("docs/screenshots/dashboard_overview.png",dpi=110,facecolor=fig.get_facecolor());print("png ok")
