# Modelo Analytics End-to-End

## Objetivo

Proyecto end-to-end para el caso Interconnect: ingesta, limpieza, análisis exploratorio, cálculo de KPIs, visualizaciones y generación de reportes reproducibles.

## Qué incluye este repositorio

- Scripts de ETL y análisis en `src/`.
- Notebooks para EDA, cálculo de KPIs y storytelling en `notebooks/`.
- Consultas SQL de ejemplo en `sql/queries.sql`.
- Estructura de datos en `data/raw/` y `data/processed/`.
- Reportes exportables en `reports/` y visuales en `images/`.

## Resultados esperados

- `data/processed/` contendrá CSV limpiados por `src/etl.py`.
- `reports/kpis.csv` será generado por `src/analysis.py`.
- Visualizaciones exportadas en `images/`.

## Stack y dependencias

- Python >=3.9
- Dependencias listadas en `requirements.txt` (pandas, numpy, matplotlib, seaborn, scikit-learn, jupyter)

## Cómo ejecutar

1. Crear y activar entorno virtual:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # Windows PowerShell
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Ejecutar ETL (ejemplo):

```bash
python src/etl.py --input data/raw --output data/processed
```

4. Calcular KPIs y generar reportes:

```bash
python src/analysis.py --input data/processed --reports reports --images images
```

5. Abrir los notebooks en `notebooks/` para reproducir análisis y visuales.

## Repositorio remoto (GitHub)

Comandos recomendados para preparar y publicar:

```bash
git add .
git commit -m "chore: initial project structure, ETL and analysis base scripts"
git branch -M main
gh repo create JuanPa7799/modelo-analytics-end-to-end --public --source . --remote origin
git push -u origin main
```

Si no usas `gh`, crea el repo en GitHub web, luego:

```bash
git remote add origin git@github.com:JuanPa7799/modelo-analytics-end-to-end.git
git push -u origin main
```
# Modelo Analytics End-to-End

## Objetivo

Proyecto end-to-end para análisis y modelado: ingesta, limpieza, análisis exploratorio, cálculo de KPIs, y generación de reportes y visualizaciones.

## Qué incluye este repositorio

- Estructura de datos (`data/raw`, `data/processed`).
- Scripts base en `src/`:
  - `etl.py` — limpieza y generación de CSV procesados.
  - `analysis.py` — cálculo de KPIs y generación de reportes.
  - `visuals.py` — helpers para gráficas.
- Notebooks reproducibles en `notebooks/` para EDA, KPIs y storytelling.
- Consultas de ejemplo en `sql/queries.sql`.

## Cómo ejecutar (local)

1. Crear entorno e instalar dependencias:

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\Activate.ps1
# Linux / macOS
source .venv/bin/activate
pip install -r requirements.txt
```

2. Ejecutar ETL (lee CSV en `data/raw` y escribe en `data/processed`):

```bash
python src/etl.py --input data/raw --output data/processed
```

3. Calcular KPIs y generar reportes/figuras:

```bash
python src/analysis.py --input data/processed --reports reports --images images
```

4. Abrir notebooks en `notebooks/` para reproducir análisis y generar entregables.

## Estructura

- data/
  - raw/
  - processed/
- notebooks/
- src/
- sql/
- reports/
- images/

## Licencia y autor

Proyecto de ejemplo — adaptarlo según políticas de la organización.
Caso End-to-End Business Analytics
Resumen
Proyecto que resuelve un caso de negocio completo: definición de KPIs, ingesta y consultas SQL, análisis exploratorio, visualización y storytelling con conclusiones accionables.

Objetivo
Resolver un problema real de negocio a partir de datos y entregar recomendaciones operativas y métricas reproducibles.

Qué hice
Definición de KPIs relevantes al negocio
Diseño y ejecución de consultas SQL para extracción
Análisis exploratorio y modelado descriptivo
Visualizaciones y storytelling para stakeholders
Simulación de decisiones y recomendaciones
Resultados esperados
Insights accionables para toma de decisiones
Dashboard estático con gráficas clave (en reports/)
Scripts reproducibles de extracción y análisis
Stack
Python, Pandas, SQL (SQLite/MySQL/Postgres), Matplotlib, Seaborn, Jupyter

Estructura del repositorio
data/ — datasets raw y procesados
notebooks/ — Jupyter notebooks (EDA, análisis, storytelling)
src/ — scripts: etl.py, analysis.py, visuals.py
sql/ — consultas y scripts SQL
images/ — gráficos exportados
reports/ — informes y exportaciones finales
docs/ — documentación complementaria