# Splitting a change in operations

Each split compares two periods of the same length, now and before, and its parts add up to the whole change. Check that sum each time. Write the queries and programs for the data you have, from these definitions.

## A share or a rate

It answers: was the work done better or worse, or did the company do other work?

It fits any share, such as orders finished on time or units scrapped. Work with groups that are alike, such as one product. The **weight** of a group is its part of what the rate is divided by: its orders for a share of orders, and its units for a share of units. The weights of each period add up to 1.

- **Done better or worse** = for each group in both periods, weight now × (rate now − rate before), added up.
- **Other work** = for each group in both periods, (weight now − weight before) × (rate before − total rate before), added up.
- **New** = for each group only in this period, weight now × (rate now − total rate before), added up.
- **Gone** = for each group only in the period before, minus weight before × (rate before − total rate before), added up.

Together they give the change in the total rate, in percentage points.

- **When the parts have opposite signs,** give each one, because the total hides them.
- **Another way to group** gives other amounts. Say which one you used and keep to it.
- **When a group has few orders,** its rate moves by chance. Join the small ones into a group of similar work.
- **When the records of a group look filled in,** do the split without it as well.

## The amount bought

It answers: did the company buy more, or pay more?

Work with one product from one supplier. Its price is the amount divided by the units.

- **Quantity** = for each one bought in both periods, (units now − units before) × price before, added up.
- **Price** = for each one bought in both periods, units now × (price now − price before), added up.
- **New** = the amount of what was bought only now.
- **Gone** = minus the amount of what was bought only before.

A product that changed supplier is gone from one and new in the other. Look for those, and compare their prices, before you call them new.

Then compare the quantity with what was sold and with what production used in the same periods.

## The work that waits

It answers: is the company keeping up?

Open at the end = open at the start + started − finished. Do it for each month or quarter. When the open work grows, more was started than finished: see whether more was started, less was finished, or both.

Divide what is open by what is finished in a usual week for the time it would take. The part that is already past its due date says how much of it is late.
