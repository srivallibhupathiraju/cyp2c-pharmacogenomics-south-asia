import pandas as pd

for pop in ["BEB", "GIH", "ITU", "PJL", "STU"]:
    gt = pd.read_csv("../data/raw/" + pop + "_c19.txt", sep="\t", names=["sample", "pos", "gt"])
    wide = gt.pivot(index="sample", columns="pos", values="gt")
    h1 = wide[94761900].str[0] + wide[94780653].str[0] + wide[94781859].str[0]
    h2 = wide[94761900].str[2] + wide[94780653].str[2] + wide[94781859].str[2]
    counts = pd.concat([h1, h2]).value_counts()
    print(pop, dict(counts))
