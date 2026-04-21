"""ETL mínimo: leer data/raw, limpiar y escribir data/processed
Uso:
    python src/etl.py --input data/raw --output data/processed
"""
import argparse
from pathlib import Path
import pandas as pd


def clean_df(df: pd.DataFrame) -> pd.DataFrame:
    # limpieza mínima: nombres columnas, tipos básicos y drop duplicados
    df = df.copy()
    df.columns = [c.strip() for c in df.columns]
    df = df.drop_duplicates()
    # convertir fechas si existen
    for col in df.columns:
        if 'date' in col.lower() or 'begin' in col.lower() or 'end' in col.lower():
            try:
                df[col] = pd.to_datetime(df[col], errors='coerce')
            except Exception:
                pass
    # convertir numerics
    for col in df.select_dtypes(include=['object']).columns:
        sample = df[col].dropna().astype(str).head(10)
        if sample.str.replace('.', '', 1).str.isnumeric().all():
            df[col] = pd.to_numeric(df[col], errors='coerce')
    return df


def run(input_dir: Path, output_dir: Path):
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Leer todos los CSV en data/raw
    for fp in sorted(input_dir.glob('*.csv')):
        name = fp.stem
        df = pd.read_csv(fp)
        df_clean = clean_df(df)
        out_fp = output_dir / f"{name}.csv"
        df_clean.to_csv(out_fp, index=False)
        print(f"Procesado: {fp.name} -> {out_fp}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', default='data/raw',
                        help='Carpeta de entrada con CSV')
    parser.add_argument('--output', default='data/processed',
                        help='Carpeta de salida')
    args = parser.parse_args()
    run(args.input, args.output)


if __name__ == '__main__':
    main()
