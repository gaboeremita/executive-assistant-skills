-- The figures behind a good answer about the finances, for fiscal year 2026 (July 2025 to June 2026)
-- against its budget and fiscal year 2025, in thousands of US dollars. Run it on the adventureworksdw
-- database. Rebuilding the company moves its dates, so change the years here first.
\set QUIET on
create temp table rate as select date_trunc('month', date) m, currencykey, avg(averagerate) per_dollar from factcurrencyrate group by 1, 2;
create temp table u as with recursive t as (
    select accountkey line, accountkey, 1 sign from dimaccount
    union all select t.line, a.accountkey, t.sign * case a.operator when '-' then -1 when '+' then 1 else 0 end from t join dimaccount a on a.parentaccountkey = t.accountkey
) select a.accountdescription line, t.accountkey, sign from t join dimaccount a on a.accountkey = t.line;
create temp table f as
select f.date::date d, extract(year from f.date + interval '6 months')::int fy, extract(month from f.date)::int mm, scenarioname sc, organizationname org, accountkey, amount, currencykey,
    amount / case when currencykey = 100 then 1 else per_dollar end usd
from factfinance f join dimscenario using (scenariokey) join dimorganization using (organizationkey)
left join rate using (currencykey) where rate.m = least(date_trunc('month', f.date), (select max(m) from rate)) or currencykey = 100 and rate.m is null;
create temp view v as select u.line, f.*, usd * sign as signed from u join f using (accountkey);

\echo '# main lines: 2025, 2026, budget 2026, budget 2027, forecast 2027, and July-August 2026 against its budget'
select line, round(sum(signed) filter (where sc='Actual' and fy=2025)::numeric/1000) a25, round(sum(signed) filter (where sc='Actual' and fy=2026)::numeric/1000) a26, round(sum(signed) filter (where sc='Budget' and fy=2026)::numeric/1000) b26, round(sum(signed) filter (where sc='Budget' and fy=2027)::numeric/1000) b27, round(sum(signed) filter (where sc='Forecast' and fy=2027)::numeric/1000) f27, round(sum(signed) filter (where sc='Actual' and fy=2027)::numeric/1000) a27, round(sum(signed) filter (where sc='Budget' and fy=2027 and mm in (7,8))::numeric/1000) b27same
from v where line in ('Net Sales','Total Cost of Sales','Gross Margin','Operating Expenses','Labor Expenses','Salaries','Commissions','Operating Profit','Other Income and Expense','Taxes','Net Income') group by 1 order by a26 desc;

\echo '# change in gross margin: from more sales at the margin before, from a different margin (against last year, against budget)'
with t as (select case when sc='Budget' then 'budget' when fy=2025 then 'last year' else 'now' end p, sum(signed) filter (where line='Net Sales') s, sum(signed) filter (where line='Gross Margin') g from v where fy=2026 or fy=2025 and sc='Actual' group by 1)
select b.p, round(((n.s-b.s)*b.g/b.s)::numeric/1000) from_sales, round((n.s*(n.g/n.s-b.g/b.s))::numeric/1000) from_margin, round((n.g-b.g)::numeric/1000) total, round((100*b.g/b.s)::numeric,2) margin_before, round((100*n.g/n.s)::numeric,2) margin_now from t n join t b on b.p<>'now' where n.p='now';

\echo '# sales against the budget by units and price, added up by organization'
with t as (select org, sum(signed) filter (where line='Net Sales' and sc='Actual') a, sum(signed) filter (where line='Net Sales' and sc='Budget') b, sum(amount) filter (where line='Units' and sc='Actual') qa, sum(amount) filter (where line='Units' and sc='Budget') qb from v where fy=2026 group by 1)
select round(sum((qa-qb)*b/qb)::numeric/1000) from_units, round(sum(qa*(a/qa-b/qb))::numeric/1000) from_price, round(sum(qa)) units, round(sum(qb)) planned from t;

\echo '# by organization: gross margin 2025 and 2026, expenses 2025 and 2026, operating profit 2025, 2026 and budget'
select org, round(sum(signed) filter (where line='Gross Margin' and fy=2025 and sc='Actual')::numeric/1000) g25, round(sum(signed) filter (where line='Gross Margin' and fy=2026 and sc='Actual')::numeric/1000) g26, round(sum(signed) filter (where line='Operating Expenses' and fy=2025 and sc='Actual')::numeric/1000) e25, round(sum(signed) filter (where line='Operating Expenses' and fy=2026 and sc='Actual')::numeric/1000) e26, round(sum(signed) filter (where line='Operating Profit' and fy=2025 and sc='Actual')::numeric/1000) p25, round(sum(signed) filter (where line='Operating Profit' and fy=2026 and sc='Actual')::numeric/1000) p26, round(sum(signed) filter (where line='Operating Profit' and fy=2026 and sc='Budget')::numeric/1000) b26 from v group by 1 order by p26;

\echo '# expenses of 2026 in months where the organization recorded none the year before'
with m as (select org, accountkey, mm, sum(usd) filter (where fy=2025) a, sum(usd) filter (where fy=2026) b from v where line='Operating Expenses' and sc='Actual' group by 1, 2, 3)
select org, round(sum(b)::numeric/1000) from m where a is null and b is not null group by rollup (org);

\echo '# salaries and headcount account by quarter, and people in the employee records by hire date'
select fy, ceil((case when mm>6 then mm-6 else mm+6 end)/3.0) q, round(sum(usd) filter (where line='Salaries')::numeric/1000) salaries, round(sum(amount) filter (where line='Headcount')/3) headcount from v where sc='Actual' and fy in (2025,2026) group by 1, 2 order by 1, 2;
select count(*) filter (where hiredate<'2025-07-01') july_2025, count(*) filter (where hiredate<'2026-07-01') july_2026 from dimemployee;

\echo '# gross margin by quarter'
select fy, ceil((case when mm>6 then mm-6 else mm+6 end)/3.0) q, round(sum(signed) filter (where line='Net Sales')::numeric/1000) sales, round(sum(signed) filter (where line='Gross Margin')::numeric/1000) margin, round(sum(signed) filter (where line='Operating Expenses')::numeric/1000) expenses, round(sum(signed) filter (where line='Operating Profit')::numeric/1000) profit from v where sc='Actual' and fy in (2025,2026) group by 1, 2 order by 1, 2;

\echo '# months of 2026 where sales and expenses were below the budget'
with m as (select mm, line, sum(signed) filter (where sc='Actual') a, sum(signed) filter (where sc='Budget') b from v where fy=2026 and line in ('Net Sales','Operating Expenses','Operating Profit') group by 1, 2) select line, count(*) filter (where a<b), count(*) from m group by 1;

\echo '# effect of exchange rates on 2026: net income at the rates of the year before'
select round(sum(signed)::numeric/1000) now, round(sum(case when v.currencykey=100 then signed else signed*r1.per_dollar/r0.per_dollar end)::numeric/1000) at_rates_before from v left join rate r1 on r1.currencykey=v.currencykey and r1.m=date_trunc('month',d) left join rate r0 on r0.currencykey=v.currencykey and r0.m=date_trunc('month',d)-interval '1 year' where line='Net Income' and sc='Actual' and fy=2026;

\echo '# operating profit of 2027 in three views: forecast, rest on budget, gap of July and August continues in every month'
with t as (select sum(signed) filter (where sc='Forecast') f, sum(signed) filter (where sc='Budget') b, sum(signed) filter (where sc='Budget' and mm in (7,8)) bc, sum(signed) filter (where sc='Actual') a from v where line='Operating Profit' and fy=2027)
select round(f::numeric/1000) forecast, round((a+b-bc)::numeric/1000) rest_on_budget, round((b+(a-bc)*6)::numeric/1000) gap_continues, round(b::numeric/1000) budget from t;

\echo '# balances at the end of each fiscal year, and equity against the net income of the year'
select d, round(sum(usd) filter (where line='Cash')::numeric/1000) cash, round(sum(usd) filter (where line='Receivables')::numeric/1000) receivables, round(sum(usd) filter (where line='Inventory')::numeric/1000) inventory, round(sum(usd) filter (where line='Current Liabilities')::numeric/1000) current_debts, round(sum(usd) filter (where line='Owners Equity')::numeric/1000) equity from v where sc='Actual' and mm=6 group by 1 order by 1;

\echo '# product lines sold to resellers below cost in 2026'
select round(sum(salesamount)::numeric/1000) sales, round(sum(salesamount-totalproductcost)::numeric/1000) loss from factresellersales where orderdate>='2025-07-01' and orderdate<'2026-07-01' and salesamount<totalproductcost;
