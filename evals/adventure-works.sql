-- The last complete fiscal year of Adventure Works Cycles against its budget, in US dollars.
-- Run it on the warehouse, adventureworksdw. The fiscal year ends in June.
WITH RECURSIVE last_year AS (
    SELECT make_date(extract(year FROM max(f.date) + interval '6 months')::int - 1, 7, 1) - interval '1 year' AS first_day,
           make_date(extract(year FROM max(f.date) + interval '6 months')::int - 1, 7, 1) AS after_last_day
    FROM factfinance f JOIN dimscenario s USING (scenariokey)
    WHERE s.scenarioname = 'Actual'
),
under AS (
    SELECT accountkey AS line, accountkey, 1 AS sign FROM dimaccount
    UNION ALL
    SELECT u.line, a.accountkey, u.sign * CASE a.operator WHEN '-' THEN -1 WHEN '+' THEN 1 ELSE 0 END
    FROM under u JOIN dimaccount a ON a.parentaccountkey = u.accountkey
),
rates AS (
    SELECT to_char(date, 'YYYY-MM') AS month, currencykey, avg(averagerate) AS per_dollar
    FROM factcurrencyrate GROUP BY 1, 2
),
dollars AS (
    SELECT f.accountkey, s.scenarioname, f.amount / CASE WHEN o.currencykey = 100 THEN 1 ELSE r.per_dollar END AS amount
    FROM factfinance f
    JOIN last_year y ON f.date >= y.first_day AND f.date < y.after_last_day
    JOIN dimscenario s USING (scenariokey)
    JOIN dimorganization o USING (organizationkey)
    LEFT JOIN rates r ON r.month = to_char(f.date, 'YYYY-MM') AND r.currencykey = o.currencykey
)
SELECT a.accountdescription AS line,
       round(sum(d.amount * u.sign) FILTER (WHERE d.scenarioname = 'Actual')::numeric) AS actual,
       round(sum(d.amount * u.sign) FILTER (WHERE d.scenarioname = 'Budget')::numeric) AS budget,
       round((sum(d.amount * u.sign) FILTER (WHERE d.scenarioname = 'Actual')
            - sum(d.amount * u.sign) FILTER (WHERE d.scenarioname = 'Budget'))::numeric) AS difference
FROM under u
JOIN dollars d USING (accountkey)
JOIN dimaccount a ON a.accountkey = u.line
WHERE a.accountdescription IN ('Net Sales', 'Standard Cost of Sales', 'Gross Margin', 'Operating Expenses', 'Labor Expenses', 'Salaries', 'Operating Profit', 'Net Income')
GROUP BY u.line, a.accountdescription
ORDER BY u.line;
