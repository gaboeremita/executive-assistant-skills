# Splitting a change in sales

Both splits compare two periods of the same length, and both add up to the whole change. Check that sum each time. Write the queries and programs for the data you have, from these definitions.

## By quantity, price and mix

It answers: did the company sell more, charge more, or sell other things?

Work with the smallest thing that is really the same in both periods, such as one product in one channel. Its **price** is what customers paid: the amount after discounts divided by the units. Leave taxes out.

Bring one table for each period, with a row for each of those things: its units, its sales before discounts and its sales. Join the two and do the split in a program. When there are too many things for one table, do the split in the query and bring back its totals.

The same thing can have a new code after a change of price or version. Match those first, so they count as one.

Then set apart what exists in only one period:

- **New:** the sales of what was sold only now.
- **Withdrawn:** minus the sales of what was sold only before.

For everything sold in both periods, where "all units" also counts only those things:

- **Quantity** = (all units now − all units before) × the average price before.
- **Mix** = for each thing, (units now − all units now × its share of the units before) × its price before, added up. It is above zero when expensive things gain ground.
- **Price** = for each thing, units now × (price now − price before), added up.

New + withdrawn + quantity + mix + price = the change in sales.

- **When list prices are recorded,** divide price in two: list price = units now × (list price now − list price before), and discount is the rest.
- **When units can't be added,** such as hours and machines, leave out mix and work out quantity for each thing: (units now − units before) × its price before. Or do the whole split inside each group whose units are alike.
- **When there are several currencies,** do the split at the exchange rates of the period before, and give the effect of the rates its own line.
- **When nearly everything is new or withdrawn,** as with projects, use the number of sales and their average size in place of units and price.

Do it for the whole and for each channel or group that sells in its own way. A split by group gives other amounts than one by product, so say which one you used and keep to it.

## By customer

It answers: did the change come from other customers, or from the same ones buying differently?

- **New:** their first purchase ever is in this period.
- **Back:** they bought before, stayed away in the period you compare with, and bought now.
- **Lost:** they bought in the period you compare with and not now. They count with minus what they bought.
- **Stayed:** they bought in both. Divide them into those who bought more and those who bought less.

New + back + lost + stayed = the change in sales.

Let the query sort the customers, because there can be millions. First, one row for each customer: the date of their first purchase ever, and their sales and orders in each period. From those rows, it gives back one row for each kind, with its customers, its part of the change and its orders in each period. A second query brings the few customers whose sales changed most.

- **Lost depends on how often people buy.** Someone who buys every two years isn't lost after one. Look at the usual time between purchases first. When it is longer than the period, or most people buy once, call them "customers who didn't buy again" and look at how many come back within that usual time.
- **The records start somewhere.** Customers of the first months look new because nothing earlier is recorded. Compare new customers only between periods with the same history behind them.
- **For those who stayed,** see whether they bought less often or less each time.
- **Dependence on a few:** the share of sales of the few largest customers, in both periods.

## Against a target

It answers: where did sales miss or beat the plan?

Use the smallest detail the target has, such as product, channel, seller or month, and take the sales of the same ones. The differences add up to the whole distance from the target.

- **When the target has units and amounts,** divide the distance in two: quantity = (units sold − units planned) × the planned price, and price is the rest.
- **When it only has amounts,** show which parts and months hold most of the distance.
- **When the target rose more than sales,** give both changes. A larger distance can come from a higher target, from lower sales or from both.
