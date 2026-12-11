import pandas as pd
import matplotlib.pyplot as plt
data = {"*1" : [54.1, 52.9, 48.0, 49.5, 43.1], "*2" : [ 32.6, 33.0, 37.3, 34.4, 41.2], "*17" : [11.0, 13.6, 14.2, 14.6, 14.2], "*3" : [2.3, 0.5, 0.5, 1.6, 1.5]}
grid = pd.DataFrame(data, index=["BEB", "GIH", "ITU", "PJL", "STU"])
grid.plot.bar(stacked=True, figsize=(8, 5), rot=0)
plt.title("CYP2C19 haplotype frequencies in South Asian populations")
plt.ylabel("Frequency (%)")
plt.legend(title="Haplotype", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.savefig("../results/haplotype_bars.png", dpi=300)
