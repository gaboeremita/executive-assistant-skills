-- The figures behind a good answer about sales, for fiscal year 2026 (July 2025 to June 2026)
-- against fiscal year 2025. Run it on the adventureworksdw database. `now` is 1 for the later year. Rebuilding the company moves its dates, so change the years here first.
\set QUIET on
create temp view s as
select 'web' ch, salesordernumber o, orderdate::date d, productkey p, customerkey::text c, null::int e, orderquantity q, unitprice*orderquantity gross, salesamount a, totalproductcost cost, discountamount disc, promotionkey pr, salesterritorykey t from factinternetsales
union all
select 'reseller', salesordernumber, orderdate::date, productkey, 'r'||resellerkey, employeekey, orderquantity, unitprice*orderquantity, salesamount, totalproductcost, discountamount, promotionkey, salesterritorykey from factresellersales;
create temp view y as select *, case when d>='2025-07-01' and d<'2026-07-01' then 1 when d>='2024-07-01' and d<'2025-07-01' then 0 end now from s;

\echo '# totals'
select coalesce(ch,'all') ch, now, count(distinct o) orders, count(distinct c) customers, sum(q) units, round(sum(a)) sales, round(sum(a-cost)) margin, round(100*sum(a-cost)/sum(a),1) pct, round(sum(disc)) disc, round(100*sum(disc)/sum(a+disc),2) discpct from y where now is not null group by now, rollup(ch) order by 1,2;

\echo '# quarters vs quota (reseller)'
select f.calendaryear, f.calendarquarter, round(f.quota) quota, round(r.a) sales, round(100*r.a/f.quota,1) pct from (select calendaryear, calendarquarter, sum(salesamountquota) quota from factsalesquota group by 1,2) f join (select extract(year from d) yy, extract(quarter from d) qq, sum(a) a from s where ch='reseller' group by 1,2) r on yy=calendaryear and qq=calendarquarter where f.calendaryear*10+f.calendarquarter between 20243 and 20263 order by 1,2;

\echo '# price quantity mix by channel, product'
with i as (select ch,p,now,sum(q) q,sum(a) a from y where now is not null group by 1,2,3), w as (select ch,p,coalesce(sum(q) filter (where now=0),0) q0,coalesce(sum(a) filter (where now=0),0) a0,coalesce(sum(q) filter (where now=1),0) q1,coalesce(sum(a) filter (where now=1),0) a1 from i group by 1,2),
b as (select *, sum(q0) over (partition by ch) t0, sum(q1) over (partition by ch) t1, sum(a0) over (partition by ch) s0 from w where q0>0 and q1>0)
select ch, round(sum(a1-a0)) both_change, round(max((t1-t0)*s0/t0)) quantity, round(sum((q1-t1*q0/t0::numeric)*a0/q0)) mix, round(sum(q1*(a1/q1-a0/q0))) price, (select round(sum(a1)) from w where w.ch=b.ch and q0=0) new, (select -round(sum(a0)) from w where w.ch=b.ch and q1=0) withdrawn from b group by ch;

\echo '# customers'
with f as (select ch,c,min(d) f from s group by 1,2), k as (select ch,c,coalesce(sum(a) filter (where now=0),0) a0,coalesce(sum(a) filter (where now=1),0) a1 from y group by 1,2)
select k.ch, case when a0>0 and a1>0 and a1>=a0 then 'stayed more' when a0>0 and a1>0 then 'stayed less' when a0>0 then 'lost' when f>='2025-07-01' then 'new' else 'back' end g, count(*), round(sum(a1-a0)) from k join f using (ch,c) where a0>0 or a1>0 group by 1,2 order by 1,2;

\echo '# subcategory change'
select ch, englishproductsubcategoryname sub, round(coalesce(sum(a) filter (where now=0),0)) a0, round(coalesce(sum(a) filter (where now=1),0)) a1, round(coalesce(sum(a) filter (where now=1),0)-coalesce(sum(a) filter (where now=0),0)) chg, round(sum(a-cost) filter (where now=1)) margin1 from y join dimproduct on productkey=p join dimproductsubcategory using (productsubcategorykey) where now is not null group by 1,2 having abs(coalesce(sum(a) filter (where now=1),0)-coalesce(sum(a) filter (where now=0),0))>200000 order by 1,5;

\echo '# territory'
select ch, salesterritoryregion r, round(coalesce(sum(a) filter (where now=0),0)) a0, round(coalesce(sum(a) filter (where now=1),0)) a1 from y join dimsalesterritory on salesterritorykey=t where now is not null group by 1,2 order by 1,2;

\echo '# below cost lines'
select ch, now, round(sum(a)) sales, round(sum(a-cost)) loss, count(distinct p) products from y where now is not null and a<cost group by 1,2 order by 1,2;

\echo '# below cost by promotion, now'
select ch, englishpromotionname, round(sum(a)) sales, round(sum(a-cost)) loss from y join dimpromotion on promotionkey=pr where now=1 and a<cost group by 1,2 order by 4 limit 12;

\echo '# promotions, now'
select ch, englishpromotionname, discountpct, round(sum(a)) sales, round(sum(disc)) disc, round(sum(a-cost)) margin from y join dimpromotion on promotionkey=pr where now=1 and disc>0 group by 1,2,3 order by 5 desc limit 14;

\echo '# sellers FY26 vs FY25 and quota'
select firstname||' '||lastname n, title, min(e.hiredate) hired, round(coalesce(sum(a) filter (where now=0),0)) a0, round(coalesce(sum(a) filter (where now=1),0)) a1, (select round(sum(salesamountquota)) from factsalesquota f join dimemployee e2 on e2.employeekey=f.employeekey where e2.firstname=e.firstname and e2.lastname=e.lastname and f.date>='2025-07-01' and f.date<'2026-07-01') quota1 from y join dimemployee e on e.employeekey=y.e where now is not null group by e.firstname,e.lastname,title order by 5 desc;

\echo '# top10 share'
select ch, now, round(100*sum(a) filter (where rk<=10)/sum(a),1) from (select ch,now,c,sum(a) a,row_number() over (partition by ch,now order by sum(a) desc) rk from y where now is not null group by 1,2,3) z group by 1,2 order by 1,2;

\echo '# biggest reseller moves'
select resellername, round(sum(coalesce(a,0)*(case when now=1 then 1 else -1 end))) chg from y join dimreseller on 'r'||resellerkey=c where now is not null group by 1 order by 2 limit 6;

\echo '# reseller by half-year/quarter'
select date_trunc('quarter',d)::date q, ch, round(sum(a)) sales, count(distinct c) cust, round(sum(a-cost)) margin from s group by 1,2 order by 2,1;
