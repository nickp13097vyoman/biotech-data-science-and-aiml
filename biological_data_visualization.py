import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(42)

# sample gene expression matrix (genes X samples)
genes = [f"gene_{i}" for i in range(1, 21)]
samples = ["ctrl_1", "ctrl_2", "ctrl_3", "treat_1", "treat_2", "treat_3"]
expr = pd.DataFrame(
  np.random.normal(loc=6.0, scale=1.2, size=(20, 6)),
  index=genes,
  columns=samples,
)

# shift specific genes to simulate up- and down-regulation
expr.loc[["gene_2", "gene_7", "gene_14"],
["treat_1", "treat_2", "treat_3"]] += 3.2
expr.loc[["gene_5", "gene_11"], ["treat_1", "treat_2", "treat_3"]] -= 2.8

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# (A) gene expression heatmap
im = axes[0].imshow(expr.values, cmap="RdBu_r",aspect="auto")
fig.colorbar(im, ax=axes[0], label="log2expression")
axes[0].set_xticks(range(len(samples)), samples, rotation=45)
axes[0].set_yticks(range(len(genes)), genes)
axes[0].set_title("gene expression heatmap")
axes[0].set_xlabel("samples")
axes[0].set_ylabel("genes")

# (B) volcano plot (synthetic log2 fold change & -log10 p-value)
log2_fc = expr[["treat_1", "treat_2", "treat_3"]].mean(axis=1) - expr[["ctrl_1", "ctrl_2", "ctrl_3"]].mean(axis=1)
pvals = np.random.uniform(1e-6, 0.5, size=len(genes))
neg_log10_p = -np.log10(pvals)

sig = (log2_fc.abs() > 1.0) & (neg_log10_p > 1.3)
axes[1].scatter(log2_fc[~sig],neg_log10_p[~sig], color="grey", alpha=0.7,label="not significant")
axes[1].scatter(log2_fc[sig], neg_log10_p[sig],color="red", alpha=0.9, label="significant")
axes[1].axhline(1.3, linestyle="--",color="black", linewidth=0.8)
axes[1].axvline(-1.0, linestyle="--",color="black", linewidth=0.8)
axes[1].axvline(1.0, linestyle="--",color="black", linewidth=0.8)
axes[1].set_title("volcano plot")
axes[1].set_xlabel("log2 fold change")
axes[1].set_ylabel("-log10 p-value")
axes[1].legend()

plt.tight_layout()
plt.savefig("bio_viz.png", dpi=300)
plt.show()
