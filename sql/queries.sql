-- Ejemplos de consultas SQL

-- 1) Join básico entre contract y personal (suponiendo tablas contract, personal)
SELECT c.customerID, c.Type, p.gender, p.Partner
FROM contract c
LEFT JOIN personal p ON c.customerID = p.customerID;

-- 2) Agregación por periodo: cancelaciones por mes (suponiendo BeginDate/EndDate)
SELECT DATEPART(year, BeginDate) AS yr, DATEPART(month, BeginDate) AS mon,
       COUNT(*) AS total_customers,
       AVG(CASE WHEN EndDate = 'No' THEN 1.0 ELSE 0 END) AS retention_rate
FROM contract
GROUP BY DATEPART(year, BeginDate), DATEPART(month, BeginDate)
ORDER BY yr, mon;

-- 3) Top-N clientes por facturación acumulada
SELECT customerID, SUM(TotalCharges) AS total_charges
FROM contract
GROUP BY customerID
ORDER BY total_charges DESC
LIMIT 10;

-- 4) Cohortes: primer mes de actividad y retención a 3 meses (esqueleto)
WITH first_date AS (
  SELECT customerID, MIN(DATE_TRUNC('month', BeginDate)) AS cohort_month
  FROM contract
  GROUP BY customerID
)
SELECT f.cohort_month, COUNT(c.customerID) AS cohort_size
FROM first_date f
JOIN contract c ON f.customerID = c.customerID
GROUP BY f.cohort_month
ORDER BY f.cohort_month;
