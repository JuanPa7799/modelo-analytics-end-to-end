"""Cálculo de KPIs y generación de reportes simples.
Uso:
    python src/analysis.py --input data/processed --reports reports --images images
"""
import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_processed(path: Path) -> pd.DataFrame:
    # carga todos los CSV y concatena
    dfs = []
    for fp in sorted(Path(path).glob('*.csv')):
        df = pd.read_csv(fp)
        dfs.append(df)
    if not dfs:
        raise FileNotFoundError('No hay CSV en input')
    if len(dfs) == 1:
        return dfs[0]
    # si hay varias tablas, hacer un merge por customerID si existe
    if all('customerID' in d.columns for d in dfs):
        out = dfs[0]
        for d in dfs[1:]:
            out = out.merge(d, on='customerID', how='left')
        return out
    return pd.concat(dfs, ignore_index=True)


def compute_kpis(df: pd.DataFrame) -> pd.DataFrame:
    # Ejemplo de KPIs: filas, %missing por columna, tasa objetivo si existe 'target'
    rows = len(df)
    kpis = {
        'rows': rows,
        'n_unique_customers': df['customerID'].nunique() if 'customerID' in df.columns else None,
        'missing_pct_avg': df.isna().mean().mean(),
    }
    if 'target' in df.columns:
        kpis['target_mean'] = df['target'].mean()
    return pd.DataFrame([kpis])


def plot_kpis(kpis: pd.DataFrame, out_img: Path):
    sns.set()
    fig, ax = plt.subplots(figsize=(6, 3))
    vals = kpis.iloc[0]
    labels = vals.index.tolist()
    ax.barh(labels, vals.fillna(0))
    plt.tight_layout()
    out_img.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_img)
    plt.close()


def run(input_dir: Path, reports_dir: Path, images_dir: Path):
    df = load_processed(input_dir)
    kpis = compute_kpis(df)
    reports_dir = Path(reports_dir)
    reports_dir.mkdir(parents=True, exist_ok=True)
    kpis_fp = reports_dir / 'kpis.csv'
    kpis.to_csv(kpis_fp, index=False)
    print(f'KPIs guardados en: {kpis_fp}')

    img_fp = Path(images_dir) / 'kpi_plot.png'
    plot_kpis(kpis, img_fp)
    print(f'Imagen KPI guardada en: {img_fp}')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', default='data/processed')
    parser.add_argument('--reports', default='reports')
    parser.add_argument('--images', default='images')
    args = parser.parse_args()
    run(args.input, args.reports, args.images)


if __name__ == '__main__':
    main()
