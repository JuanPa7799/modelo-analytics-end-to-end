Commits recomendados:

1. Initial project structure and base scripts
   git add .
   git commit -m "chore: initial project structure, ETL and analysis base scripts"

2. Add notebooks for EDA and KPIs
   git add notebooks/
   git commit -m "feat: add notebooks 01_EDA, 02_Analisis_KPIs, 03_Report_Storytelling"

3. Update README and requirements
   git add README.md requirements.txt
   git commit -m "docs: README and requirements"

Push to GitHub (ejemplo con gh):

```bash
git branch -M main
gh repo create <owner>/modelo-analytics-end-to-end --public --source . --remote origin
git push -u origin main
```

Si no usa `gh`, crear repo en GitHub web, añadir remote y push:

```bash
git remote add origin git@github.com:<owner>/modelo-analytics-end-to-end.git
git push -u origin main
```
