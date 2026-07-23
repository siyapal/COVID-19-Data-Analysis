import pandas as pd

df = pd.read_csv("covid_19.csv")

print("Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())
import pandas as pd

df = pd.read_csv("covid_19.csv")
remove_list = [
    "All",
    "Europe",
    "Asia",
    "North-America",
    "South-America",
    "Africa",
    "Oceania"
]

df = df[~df["country"].isin(remove_list)]

top_cases = df.sort_values(
    by="Cases",
    ascending=False
)

print(top_cases[["country","Cases"]].head(10))
df["Death_Rate"] = (df["Deaths"] / df["Cases"]) * 100

top_death_rate = df.sort_values(
    by="Death_Rate",
    ascending=False
)

print("\nTop 10 Death Rates:")
print(top_death_rate[["country","Death_Rate"]].head(10))
df["Recovery_Rate"] = (df["Recovered"] / df["Cases"]) * 100

top_recovery = df.sort_values(
    by="Recovery_Rate",
    ascending=False
)

print("\nTop 10 Recovery Rates:")
print(top_recovery[["country","Recovery_Rate"]].head(10))
import matplotlib.pyplot as plt

top10 = df.sort_values(
    by="Cases",
    ascending=False
).head(10)

plt.figure(figsize=(12,6))

plt.bar(top10["country"], top10["Cases"])

plt.title("Top 10 Countries by COVID Cases")
plt.xlabel("Country")
plt.ylabel("Cases")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()
df.to_csv("cleaned_covid_data.csv", index=False)

print("Cleaned dataset saved successfully!")