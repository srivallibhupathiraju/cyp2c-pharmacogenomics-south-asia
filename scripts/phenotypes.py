import pandas as pd

c9_map = {"00": "*1", "10": "*2", "01": "*3"}
c19_map = {"000": "*1", "100": "*17", "010": "*3", "001": "*2"}
c9_score = {"*1": 1.0, "*2": 0.5, "*3": 0.0}
c19_func = {"*1": "normal", "*17": "increased", "*2": "none", "*3": "none"}

def c9_pheno(a, b):
    s = c9_score[a] + c9_score[b]
    if s == 2:
        return "Normal"
    if s >= 1:
        return "Intermediate"
    return "Poor"

def c19_pheno(a, b):
    f = sorted([c19_func[a], c19_func[b]])
    if f == ["increased", "increased"]:
        return "Ultrarapid"
    if f == ["increased", "normal"]:
        return "Rapid"
    if f == ["normal", "normal"]:
        return "Normal"
    if f == ["none", "none"]:
        return "Poor"
    return "Intermediate"

def haplos(path, positions, mapping):
    gt = pd.read_csv(path, sep="\t", names=["sample", "pos", "gt"])
    wide = gt.pivot(index="sample", columns="pos", values="gt")
    h1 = wide[positions[0]].str[0]
    h2 = wide[positions[0]].str[2]
    for p in positions[1:]:
        h1 = h1 + wide[p].str[0]
        h2 = h2 + wide[p].str[2]
    return h1.map(mapping), h2.map(mapping)

rows = []
for pop in ["BEB", "GIH", "ITU", "PJL", "STU"]:
    a1, a2 = haplos("../data/raw/" + pop + "_gt.txt", [94942290, 94981296], c9_map)
    b1, b2 = haplos("../data/raw/" + pop + "_c19.txt", [94761900, 94780653, 94781859], c19_map)
    for s in a1.index:
        rows.append({"pop": pop, "sample": s, "c9": c9_pheno(a1[s], a2[s]), "c19": c19_pheno(b1[s], b2[s])})

df = pd.DataFrame(rows)
df.to_csv("../results/phenotypes.csv", index=False)

print("CYP2C9 phenotypes (%)")
print((df.groupby("pop")["c9"].value_counts(normalize=True).unstack(fill_value=0) * 100).round(1))
print()
print("CYP2C19 phenotypes (%)")
print((df.groupby("pop")["c19"].value_counts(normalize=True).unstack(fill_value=0) * 100).round(1))
df["both"] = df["c9"].isin(["Intermediate", "Poor"]) & df["c19"].isin(["Intermediate", "Poor"])
print()
print("Impaired in BOTH genes (%)")
print((df.groupby("pop")["both"].mean() * 100).round(1))
from scipy.stats import fisher_exact
tab = pd.crosstab(df["c9"].isin(["Intermediate", "Poor"]), df["c19"].isin(["Intermediate", "Poor"]))
print()
print(tab)
print(fisher_exact(tab))
