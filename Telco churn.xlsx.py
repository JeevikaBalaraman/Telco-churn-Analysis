import pandas as pd
import matplotlib.pyplot as plt
churn=pd.read_excel("Updated_Telco_Churn.xlsx")
rows,cols = churn.shape
print("Rows:", rows)
print("Columns:", cols)
print(churn.columns)
print(churn.dtypes)
print(churn.isnull().sum())
print(churn["CustomerID"].duplicated().sum())
print("______________1_total customers_______________")
print("Total Customers:",len(churn))
print("______________2_churn risk count_______________")
print(churn["Risk"].value_counts(normalize=True) * 100)
print(churn["Risk"].value_counts())
print("______________3_city wise customer_______________")
print(churn["City"].value_counts())
print("______________4.Tenure group________________")
print(churn["Tenure Group"].value_counts())
print("______________5.Total monthly charge________________")
print("Monthly Charges:",churn["Monthly Charges"].sum())
avg_monthly_charge=churn["Monthly Charges"].mean()
print("Monthly Charges:",avg_monthly_charge)
print("______________6.Total Charges________________")
churn["Total Charges"] = pd.to_numeric(churn["Total Charges"], errors="coerce")
print(print("Total Charges:", churn["Total Charges"].sum()))
print("______________7.Charge Category________________")
max_monthly_charge=churn["Monthly Charges"].max()
print("Max Monthly Charges:",max_monthly_charge)
print("Avg Monthly Charges:",avg_monthly_charge)
min_monthly_charge=churn["Monthly Charges"].min()
print("Min Monthly Charges:",min_monthly_charge)
print(print("Total Charges:", churn["Charge Category"].value_counts()))
print("______________8.city_wise_churn________________")
city_wise_churn=churn.groupby("City")["Risk"].value_counts()
print("city_wise_churn:",city_wise_churn)
print("______________9.Tenure group wise customers________________")
Tenure_group_wise_customers=churn.groupby("Tenure Group")["CustomerID"].count()
print("Tenure_group_wise_customers:",Tenure_group_wise_customers)
print("_____________10.Tenure Group vs Risk analysis_________________")
Tenure_Group_vs_Risk = pd.crosstab(churn["Tenure Group"], churn["Risk"], normalize="index") * 100
print("Tenure_Group_vs_Risk:",Tenure_Group_vs_Risk)
Tenure_Group_vs_Risk_count= pd.crosstab(churn["Tenure Group"], churn["Risk"])
print("Tenure_Group_vs_Risk_count:",Tenure_Group_vs_Risk_count)
print("_____________11.Tenure Group vs Risk analysis chart_________________")
lie=Tenure_Group_vs_Risk_count.plot(kind="bar", stacked=True)
plt.title("Tenure Group vs Risk (%)")
plt.ylabel("Percentage")
plt.xlabel("Tenure Group")
plt.legend(title="Risk")
plt.show()
print("_____________12.Charge Category vs Risk_________________")
Charge_Category_vs_Risk=pd.crosstab(churn["Charge Category"], churn["Risk"])
print("Charge_Category_vs_Risk:",Charge_Category_vs_Risk)
print("_____________13.Charge Category vs Risk chart_________________")
lie=Charge_Category_vs_Risk.plot(kind="bar", stacked=True)
plt.title("Tenure Group vs Risk")
plt.ylabel("Risk")
plt.xlabel("Tenure Group")
plt.legend(title="Risk")
plt.show()
print("_____________14.High Risk Customer count_________________")
high_risk_pct = (churn["Risk"] == "High Risk").mean() * 100
print("high_risk_pct:",high_risk_pct)
low_risk_pct = (churn["Risk"] == "Low Risk").mean() * 100
print("low_risk_pct:",low_risk_pct)
print("_____________15.New vs Loyal customers count________________")
new_count = (churn["Tenure Group"] == "New").sum()
loyal_count = (churn["Tenure Group"] == "Loyal").sum()
print("New:", new_count)
print("Loyal:", loyal_count)
print("_____________16.Average count (if numeric) per category________________")
category_Average_count=churn.groupby("Tenure Group")["Monthly Charges"].mean()
print("category_Average_count:",category_Average_count)
print("-----------17.Country + Risk combination-----------")
print(churn.groupby(["Country","Risk"]).size())
print("-----------18.Most common Tenure Group-----------")
print(churn["Tenure Group"].value_counts().idxmax())
print("-----------19.Highest High Risk Tenure Group-----------")
ct = pd.crosstab(churn["Tenure Group"], churn["Risk"], normalize="index")*100
print(ct["High Risk"].idxmax())
print("-----------20.Lowest churn Charge Category-----------")
ct2 = pd.crosstab(churn["Charge Category"], churn["Risk"], normalize="index")*100
print(ct2["High Risk"].idxmin())
print("-----------21.High Risk customers-----------")
print(churn[churn["Risk"]=="High Risk"].head())
print("-----------22.Top 10 High Risk + New-----------")
print(churn[(churn["Risk"]=="High Risk") & (churn["Tenure Group"]=="New")].head(10))
print("-----------23.Churn rate per Country-----------")
print(pd.crosstab(churn["Country"], churn["Risk"], normalize="index")*100)
print("-----------24.Pivot Table-----------")
print(pd.pivot_table(churn, index="Tenure Group", columns="Risk", aggfunc="size", fill_value=0))
print("-----------25.Create Risk Flag-----------")
churn["Risk_Flag"] = churn["Risk"].apply(lambda x: 1 if x=="High Risk" else 0)
print(churn[["Risk","Risk_Flag"]].head())
print("-----------26.Sort by Risk-----------")
print(churn.sort_values(by="Risk", ascending=False).head())
print("-----------27.Summary-----------")
print(churn.describe(include="all"))
print("-----------28.Country + Tenure + Risk-----------")
print(churn[(churn["Country"]=="United States") &
            (churn["Tenure Group"]=="New") &
            (churn["Risk"]=="High Risk")].head())
print("-----------29.Highest churn hotspot (multi-feature)-----------")

hotspot = pd.crosstab(
    [churn["Tenure Group"], churn["Contract"], churn["Charge Category"]],
    churn["Risk"],
    normalize="index"
) * 100

print(hotspot["High Risk"].sort_values(ascending=False).head(10))
print("-----------30.High value + High Risk customers-----------")

high_value_risk = churn[
    (churn["Risk"] == "High Risk") &
    (churn["Monthly Charges"] > churn["Monthly Charges"].mean())
]

print(high_value_risk.head())
print("Count:", len(high_value_risk))
print("------------------------------------------compeleted---------------------------------------------")


