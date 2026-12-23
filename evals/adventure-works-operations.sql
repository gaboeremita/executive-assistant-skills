-- The figures behind a good answer about operations, for fiscal year 2026 (July 2025 to June 2026)
-- against fiscal year 2025. Run it on the db container, starting in the adventureworksdw database: it
-- moves to the operational database for the parts and the production steps. Rebuilding the company
-- moves its dates, so change the dates here first. Stock is the one of the last warehouse load.
\set QUIET on
\c adventureworksdw
create temp view w as select *, extract(year from enddate + interval '6 months')::int fy, enddate <= duedate on_time from factworkorder;

\echo '# work orders by fiscal year'
select fy, count(*) orders, round(100.0*avg(on_time::int),1) on_time, sum(orderquantity) units, sum(scrappedquantity) scrapped, round(100.0*sum(scrappedquantity)/sum(orderquantity),3) scrap_rate, round(sum(scrappedquantity*standardcost)) scrap_cost, sum(scrappedquantity) filter (where standardcost=0) scrapped_without_cost, count(*) filter (where scrappedquantity*100.0/orderquantity>3) over_3_percent from w join dimproduct using (productkey) group by 1 order by 1;

\echo '# on time by quarter (goal 80, investigate under 60)'
select date_trunc('quarter', enddate)::date quarter, count(*) orders, round(100.0*avg(on_time::int),1) on_time from w where enddate>='2024-07-01' group by 1 order by 1;

\echo '# on time with and without recorded steps, and by kind of product'
select fy, hasrecordedsteps steps, count(*) orders, round(100.0*avg(on_time::int),1) on_time from w group by 1, 2 order by 1, 2;
select coalesce(englishproductcategoryname, 'Parts') kind, count(*) orders, round(100.0*avg(on_time::int),1) on_time from w join dimproduct using (productkey) left join dimproductsubcategory using (productsubcategorykey) left join dimproductcategory using (productcategorykey) where fy=2026 group by 1 order by 2 desc;

\echo '# change in the on-time rate, 2025 to 2026, by product: other products made, or each one better or worse'
with p as (select productkey, count(*) filter (where fy=2025) n0, count(*) filter (where fy=2026) n1, avg(on_time::int) filter (where fy=2025) r0, avg(on_time::int) filter (where fy=2026) r1 from w group by 1),
t as (select sum(n0) t0, sum(n1) t1, sum(n0*r0)/sum(n0) r from p)
select round(100*sum((n1/t1-n0/t0)*(coalesce(r0,r1)-r)),2) mix, round(100*sum(n1/t1*(coalesce(r1,r0)-coalesce(r0,r1))),2) rate, round(100*(sum(n1*r1)/max(t1)-max(r)),2) total from p, t;

\echo '# open and overdue at the end of each quarter'
select q::date - 1 as day, count(*) open, count(*) filter (where duedate < q) overdue from generate_series(timestamp '2025-07-01', '2026-10-01', '3 months') q join w on startdate < q and (enddate >= q or enddate is null) group by q order by q;

\echo '# scrap by month of 2026 (goal 0.25, investigate over 0.5), and the orders behind January'
select to_char(enddate,'YYYY-MM') m, round(100.0*sum(scrappedquantity)/sum(orderquantity),3) rate, sum(scrappedquantity) units from w where fy=2026 group by 1 order by 1;
select workorderkey, englishproductname, scrappedquantity, orderquantity, scrapreason from w join dimproduct using (productkey) where w.enddate>='2026-01-01' and w.enddate<'2026-02-01' order by 3 desc limit 4;

\echo '# purchases by fiscal year, and the change in amount: more units, other prices, products bought in one year only'
create temp view b as select *, extract(year from orderdate + interval '6 months')::int fy from factpurchaseorder;
select fy, count(distinct purchaseorderkey) orders, round(sum(purchaseamount)) amount, round(100*sum(rejectedquantity)/sum(receivedquantity),2) rejected, round(sum(rejectedquantity*unitprice)) rejected_amount from b group by 1 order by 1;
with p as (select productkey, vendorkey, sum(orderquantity) filter (where fy=2025) q0, sum(purchaseamount) filter (where fy=2025) a0, sum(orderquantity) filter (where fy=2026) q1, sum(purchaseamount) filter (where fy=2026) a1 from b group by 1, 2)
select round(sum((q1-q0)*a0/q0) filter (where q0>0 and q1>0)) quantity, round(sum(q1*(a1/q1-a0/q0)) filter (where q0>0 and q1>0)) price, round(sum(a1) filter (where q0 is null)) only_now, -round(sum(a0) filter (where q1 is null)) only_before, round(sum(coalesce(a1,0))-sum(coalesce(a0,0))) total from p;

\echo '# purchases without March to May, which have no orders in 2025'
select fy, round(sum(purchaseamount)) amount, sum(orderquantity) units, round(100*sum(rejectedquantity)/sum(receivedquantity),2) rejected from b where fy in (2025,2026) and extract(month from orderdate) not in (3,4,5) group by 1 order by 1;

\echo '# vendors over 5% rejected: in 2026, and in the last 12 months of the records (the company''s own rule)'
select count(*) vendors, count(*) filter (where r>5) over_5, count(*) filter (where r>5 and preferredvendorstatus) preferred from (select vendorkey, 100*sum(rejectedquantity)/sum(receivedquantity) r from b where fy=2026 group by 1) x join dimvendor using (vendorkey);
select vendorname, preferredvendorstatus preferred, round(100*sum(rejectedquantity)/sum(receivedquantity),2) rejected, round(sum(rejectedquantity*unitprice)) amount from b join dimvendor using (vendorkey) where orderdate>='2025-12-01' and orderdate<'2026-12-01' group by 1, 2 having 100*sum(rejectedquantity)/sum(receivedquantity)>5 order by 3 desc;
select count(*) products, count(*) filter (where v=1) with_one_vendor from (select productkey, count(distinct vendorkey) v from factpurchaseorder group by 1) x;

\echo '# stock on the day of the last load, and days of inventory'
with s as (select orderdate, totalproductcost from factinternetsales union all select orderdate, totalproductcost from factresellersales), e as (select date_trunc('month', max(orderdate)) e from s)
select max(date)::date as day, sum(unitsinstock) units, round(sum(stockvalue)) value, sum(unitsinstock) filter (where stockvalue=0) units_without_cost, (select round(sum(totalproductcost)) from s, e where orderdate>=e-interval '1 year' and orderdate<e) cost_of_sales, round(365*sum(stockvalue)/(select sum(totalproductcost) from s, e where orderdate>=e-interval '1 year' and orderdate<e)) days from factproductinventory;

\c adventureworks
\echo '# stock of products nobody can buy any more, by whether production still used them in the 12 months to September 2026'
with s as (select productid, sum(quantity) q from production.productinventory group by 1), used as (select distinct componentid productid from production.workorder w join production.billofmaterials m on m.productassemblyid=w.productid and m.startdate<=w.startdate and (m.enddate is null or m.enddate>w.startdate) where w.startdate>='2025-10-01')
select c.name kind, used.productid is not null as used, count(*) products, sum(q) units, round(sum(q*standardcost)) value from production.product p join s using (productid) join production.productsubcategory using (productsubcategoryid) join production.productcategory c using (productcategoryid) left join used using (productid) where sellenddate is not null group by rollup (used.productid is not null, c.name) order by 2, 5 desc;

\echo '# stock beyond 12 months of demand (sales and use in production, October 2025 to September 2026)'
with s as (select productid, sum(quantity) q from production.productinventory group by 1), sold as (select productid, sum(orderqty) n from sales.salesorderdetail join sales.salesorderheader using (salesorderid) where orderdate>='2025-10-01' and orderdate<'2026-10-01' group by 1),
used as (select componentid productid, sum(perassemblyqty*orderqty) n from production.workorder w join production.billofmaterials m on m.productassemblyid=w.productid and m.startdate<=w.startdate and (m.enddate is null or m.enddate>w.startdate) where w.startdate>='2025-10-01' and w.startdate<'2026-10-01' group by 1),
x as (select p.*, q, coalesce(sold.n,0)+coalesce(used.n,0) demand from s join production.product p using (productid) left join sold using (productid) left join used using (productid))
select case when sellenddate is not null then 'no longer sold' when finishedgoodsflag then 'sold' else 'part' end kind, count(*) products, count(*) filter (where demand=0) without_demand, round(sum((q-demand)*standardcost)) value from x where q>demand group by rollup (1) order by 1;

\echo '# bought parts under their safety stock and at their reorder point, and products without a stock record'
with s as (select productid, sum(quantity) q from production.productinventory group by 1)
select count(*) filter (where not makeflag and not finishedgoodsflag and q is not null) bought_parts, count(*) filter (where not makeflag and not finishedgoodsflag and q<safetystocklevel) under_safety, count(*) filter (where not makeflag and not finishedgoodsflag and q<=reorderpoint) at_reorder, count(*) filter (where q is null) without_record from production.product left join s using (productid);

\echo '# customer orders of 2026 shipped after their due date'
select count(*) orders, count(*) filter (where shipdate>duedate) late, min(shipdate::date-orderdate::date) fastest, max(shipdate::date-orderdate::date) slowest from sales.salesorderheader where orderdate>='2025-07-01' and orderdate<'2026-07-01';
