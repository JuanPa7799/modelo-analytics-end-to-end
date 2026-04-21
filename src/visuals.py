import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


def distribution_plot(df, column, out_fp: Path):
    sns.set()
    fig, ax = plt.subplots(figsize=(6, 4))
    df[column].dropna().astype(str).value_counts().head(
        20).plot(kind='bar', ax=ax)
    plt.tight_layout()
    out_fp.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_fp)
    plt.close()
