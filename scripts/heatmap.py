import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {"BEB":[32.6,11.0,2.3,1.7,11.6], "GIH":[33.0,13.6,0.5,4.9,13.1], "ITU":[37.3,14.2,0.5,2.5,10.3], "PJL":[34.4,14.6,1.6,5.2,9.9], "STU":[41.2,14.2,1.5,2.9,9.8], "EUR":[14.5,22.3,0.0,12.4,7.3], "AMR":[10.4,12.0,0.0,9.9,3.7], "EAS":[31.3,1.5,5.6,0.1,3.3], "AFR":[17.0,23.6,0.2,0.8,0.2]}

grid = pd.DataFrame(data, index=["CYP2C19*2", "CYP2C19*17", "CYP2C19*3", "CYP2C9*2", "CYP2C9*3"])

plt.figure(figsize=(10, 4))
sns.heatmap(grid, annot=True, fmt=".1f", cmap="Reds", linewidths=0.5, cbar_kws={"label": "Allele frequency (%)"})
plt.axvline(x=5, color="black", linewidth=2)
plt.title("CYP2C19 and CYP2C9 allele frequencies by population")
plt.xlabel("Population")
plt.ylabel("")
plt.tight_layout()
plt.savefig("../results/heatmap.png", dpi=300)
