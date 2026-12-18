# Report builder next to Altegio Pro

Names were checked against production on 2026-12-17. Columns and measures that exist only for chains were not checked.

## Contents

- Which source to use
- Query rules
- Money
- Appointments
- Team
- Clients
- Services and products
- Lines to say for the rows where the report builder is the default

## Which source to use

- Pro (`analytics_*` tools) is the default. Its numbers are the ones on the Analytics screens.
- Use the report builder only for a cut Pro cannot make, and for the rows below where "Default" says report builder. Examples: products without memberships and gift cards; memberships and gift cards sold by sale date (row "Memberships sold; gift cards sold"); what is left on memberships, gift cards and loyalty cards; sales of a team member who was deleted; appointments or service lines grouped by a column that no Pro report has.
- Not every business has the report builder. If your tools do not include `list_analytics_locations`, `list_analytics_datasets`, `describe_analytics_dataset` and `run_analytics_query`, whatever their connection is called, or `list_analytics_locations` does not return the Location, use Pro and the rules of the skill.
- Say which source each number came from. For a report-builder number end with `Source: report builder, <dataset>, <measure>, <filters you pinned>, <period with dates>, <Location name>`. Two sources in one answer: one `Source:` line for each, and name the number it belongs to.
- When "Against Pro" says the numbers differ, say the difference in the "This counts" line. The person may compare your number with the screen.
- Do not add, subtract or divide a Pro number and a report-builder number, unless "Against Pro" says they are equal.

## Query rules

1. Call `list_analytics_datasets`, then `describe_analytics_dataset` for the dataset you need. Take the names of measures, filters and values from the description, not from this file.
2. This file uses the names on production. If the description returns another name, use the one the description returns.
3. Pin every filter the description marks as mandatory for the measure.
4. Measures with different mandatory filters cannot share one query: the server answers `incompatible_measures`. Run one query for each. An amount and a count often need two queries; divide them yourself for an average.
5. Money measures end in `_minor` and return hundredths of the currency unit. Divide by 100 before you show the number.
6. Yes-or-no filters take `true` or `false`, not `1` or `0`.
7. Time buckets are day, week or month. For a quarter or a year, run one query for the whole period without a bucket. Add up months only for amounts and counts of rows. Never add up `unique_clients_count`, averages or shares: one client who came in three months is one client of the quarter.
8. On `appointments` the server holds `is_deleted = false` for every measure. Deleted appointments, which are the cancelled ones, cannot be counted here: take them from Pro.
9. A measure that the description does not list does not exist yet. Do not guess its name; use Pro.
10. A period is `from`, inclusive, and `to_exclusive`: for September pass the first day of October. Pro tools take an inclusive `date_to`. Check the dates when you move a question from one source to the other.
11. `list_analytics_datasets` returns `period_from` and `built_at` of each dataset. Every query result repeats them in `query.generation`; a result from a snapshot dataset also carries `query.snapshot.as_of`. Data before `period_from` does not exist here, and changes made after `built_at` are not in. If the asked period starts before `period_from`, use Pro, or give the number and say from which date it counts.
12. One query covers one Location. For several Locations run the same query for each. Add up across Locations only amounts with the same `currency_code` and counts of rows. Never add up `unique_clients_count`, `new_clients_count`, `lost_clients_count`, averages, shares or balances: a membership or gift card that works in several Locations shows in the balances of each of them.

## Money

| What is asked | Dataset | Measure | Filters to pin | Against Pro | Default |
|---|---|---|---|---|---|
| Services revenue | `appointments` | `money_due_amount_sum_minor` | `attendance_code = 1` | Equal to `overview` `revenue.services` when there are no auto-paid appointments; Pro adds those. Checked on live data to the cent. | Pro |
| Services revenue, by service line | `service_product_lines` | `money_due_amount_sum_minor` | `position_nature = service`, `sale_direction = service_line`, `line_state = active_current_service_line`, `attendance_code = 1` | The same number as the row above. | Pro |
| Products without memberships and gift cards | `service_product_lines` | `money_due_amount_sum_minor` | `position_nature = product_position_other`, `sale_direction = product_sale`, `line_state = active_delivered` | Not the same number as `overview` `revenue.products`: Pro also counts memberships and gift cards sold. The edges of the period and product returns can differ too; this was not measured. Payments from client accounts are in neither. | Report builder |
| Memberships sold; gift cards sold | `service_product_lines` | `lines_count` for the number, `money_due_amount_sum_minor` for the amount | `position_nature = membership_sale` or `gift_card_sale`, `sale_direction = product_sale`, `line_state = active_delivered` | The same sale rows that Pro holds inside `revenue.products`. Counts and amounts matched the membership and gift-card rows of `product_sales` on the data checked (one location, one month; those rows were told apart by title). Pro's own fields (`day_end_report`) are payments by payment date, so they differ. | Report builder |
| Payments for memberships; for gift cards | `cash_movements` | `cash_amount_sum_minor` | `economic_class = loyalty_instrument_settlement`, `loyalty_instrument_settlement_kind = membership_sale_receipt` or `gift_card_sale_receipt`, `movement_state = active_current` | Payments made in the period, for sales of any date. Equal by rule to `client_cash_receipts` `totals.streams.memberships` / `totals.streams.gift_cards`. Equal on the data checked (one location, two months). | Pro for whole months |
| Client-account top-ups | `cash_movements` | `cash_amount_sum_minor` | `economic_class = loyalty_instrument_settlement`, `loyalty_instrument_settlement_kind = client_account_top_up`, `movement_state = active_current` | Equal by rule to `client_cash_receipts` `totals.streams.client_account_topups` and to the top-up part of `overview` `revenue.total`. The first day of the period is not exact here. Equal on the data checked (one location, two months; one of them had no top-ups). | Pro for whole months, else report builder |
| Total revenue | three queries: services, product lines with memberships and gift cards (`position_nature` in `product_position_other`, `membership_sale`, `gift_card_sale`), top-ups | as in the rows above | as in the rows above | No single measure. The parts use the same base as `revenue.total`; product dates and returns can differ. On the data checked (one Location, two months) the three parts matched Pro's total exactly in one month and were one product sale lower in the other: `analytics_get_overview` cuts product sales by a window shifted a few hours from Location time, so it put a sale made in the first hours after local midnight on the day after the period into the period's last day. The report builder, `analytics_get_daily_series` and `analytics_get_product_sales` put that sale on its local day. | Pro |
| Money received for sales | `cash_movements` | `cash_received_sum_minor` | as the description marks | Payments for services, products, memberships and gift cards. No top-ups, no other income. Equal to no Pro field; on the data checked (one location, two months) it equalled the sum of the `client_cash_receipts` streams for services, products, memberships and gift cards. | Pro |
| Income or expenses by class | `cash_movements` | `cash_amount_sum_minor` | `movement_state = active_current` and one `economic_class`: `external_income` (income without memberships, gift cards and top-ups), `loyalty_instrument_settlement` (those three), `external_expense` | The income classes added up were equal to `client_cash_receipts` `totals.posted_income_net` on the data checked (one location, two months). | Pro |
| Number of cash operations | `cash_movements` | `cash_transactions_count` | `movement_state = active_current`; leave out `economic_class = internal_transfer` | Without these two filters the count holds cancelled operations and both sides of every transfer between accounts. Not compared with Pro. | Report builder |
| Covered without money: points, gift cards, memberships, client account together | `service_product_lines` | `non_cash_coverage_amount_sum_minor` | the line filters of the service or product rows above | Differs from all three "discounts" of Pro. Do not add it to the usage journals (`memberships_and_gift_cards_usage`, `loyalty_card_operations`): they show the same write-off from the other side. | Pro `service_profitability` `payments` |
| Money matched to lines | `service_product_lines` | `money_received_amount_sum_minor` and `money_due_amount_sum_minor`, in two queries | the line filters of the service or product rows above; `cash_mapping_status = exact` for `money_received_amount_sum_minor` only | The two measures cannot share one query: the server answers 422 `incompatible_measures`, because `cash_mapping_status` is mandatory for the first one only. Differs from `revenue_leakage`, the `categories[]` item with `key: completed_but_not_marked_paid` → `observed_count`. `client_id` can be grouped on production; a list by client was not checked. | Pro |
| Pay for services and sales | `service_product_lines` | `payroll_all_team_members_amount_sum_minor`, `payroll_for_team_member_amount_sum_minor` | the line filters above; the description pins `payroll_attribution_status` (`complete`, `receipts_pending`; for the second measure also `team_member_only`) | Confirmed payroll calculations by line; salary, hourly pay, bonuses, penalties and group events are not in it. Equal to `service_profitability` `team_member_compensation` on the data checked (one location, one month). | Report builder for a cut by line, else Pro |

Traps:
- Do not use `net_amount_after_loyalty_discount_sum_minor` for services revenue. It does not take off payments by loyalty points, gift card, membership or client account, so it is higher than the screen whenever such payments exist.
- Do not use `visits` for revenue "as on the screen". It has no memberships, gift cards or products sold outside a visit, and it misses arrived appointments that have no visit.
- `cash_received_sum_minor` has no top-ups.
- Do not subtract `money_received_amount_sum_minor` from `money_due_amount_sum_minor` and call the result a debt. The first holds only payments matched to a line exactly, so the difference also holds payments that could not be matched. For appointments not paid in full use Pro `revenue_leakage`.
- `memberships_and_gift_cards` by `sold_date` is a third number for memberships and gift cards sold, next to sale lines and payments. It also holds those that work in this Location but were sold in another Location of the chain: pin `sale_origin_location_id` to the Location to leave them out. Pinned so, it matched the sale lines on the data checked (one Location, one month for each kind). Its `sale_price_sum_minor` is the price after discounts, not the list price.
- For payments by payment method group `cash_movements` by `payment_method_slug`, `payment_method_status` and `location_payment_method_id` together, not by `payment_method_slug` alone.
- Titles of cash accounts (`account_title`) are typed by the business and can hold a person's name or a bank account number. Show them to the person who asked; leave them out of anything meant for people outside the business.

## Appointments

| What is asked | Dataset | Measure | Filters to pin | Against Pro | Default |
|---|---|---|---|---|---|
| All appointments | `appointments` | `appointments_count` | none beyond the mandatory ones | Equal to `appointments_breakdown` `total_count`. Lower than `overview` `appointments.total_count` by the deleted appointments. | Either |
| Arrived appointments | `appointments` | `appointments_count` | `attendance_code = 1` | Equal to `overview` `appointments.completed_count`. Checked on live data. | Pro |
| Visits | `visits` | `attended_visits_count` | the mandatory `value_scope_status` | A visit with at least one arrived, non-deleted appointment. Arrived appointments without a visit are not in it: these are the walk-ins, appointments without a client card. At a Location that serves many walk-ins they held about a quarter of the value of services on the data checked (two Locations, three months). Pro has no equal field. | Report builder when the person asks for visits |
| No-shows | `appointments` | `appointments_count` | `attendance_code = -1` | Equal to the `no_show` slice of `appointments_breakdown`, and to `revenue_leakage`, the `categories[]` item with `key: no_show_appointments` → `observed_count`, when its `coverage.complete` is true. Checked on live data. | Either |
| Waiting and confirmed | `appointments` | `appointments_count` | `attendance_code` 0 and 2 | Equal to `overview` `appointments.pending_count`. Checked on live data. | Pro |
| Upcoming appointments and their value | `appointments` | `appointments_count`, `money_due_amount_sum_minor` | `scheduled_start_local` later than today | Differs: Pro counts after the end of the chosen period and takes the value from another price field. | Report builder |
| Cancelled appointments | — | — | — | Cannot be counted here. | Pro only |
| Online bookings and sources | `appointments`, grouped by `appointment_source`, or by `bookform_id`, `bookform_title` | `appointments_count` | none beyond the mandatory ones | Counts matched `appointments_breakdown` with `group_by: source` bucket by bucket on the data checked (one location, one month). The buckets have other names here, and one bucket here held two of Pro's. | Pro |
| Who created the appointment | see "Receptionists" in "Team" | | | | |

Say for upcoming appointments: "This counts appointments that start after today, without deleted ones. The amount is the price to pay in money at today's price." Whether prepayments already made are taken off was not checked: do not call it a debt.
Say for visits: "A visit is all appointments of a client in one coming. Arrived appointments without a visit are not counted."

## Team

| What is asked | Dataset | Measure | Filters to pin | Against Pro | Default |
|---|---|---|---|---|---|
| Occupancy by clients who arrived | `team_member_working_time` | `service_attended_within_schedule_seconds_sum` divided by `working_union_seconds_sum` | as the description marks | Differs from `overview` `occupancy_percent`; on live data it was lower. Here schedules of deleted team members are in and cannot be filtered out; appointments are cut to the schedule and overlaps count once; group events and appointments without services are out. | Pro |
| Occupancy by bookings | same | `service_booked_within_schedule_seconds_sum` divided by `working_union_seconds_sum` | as the description marks | Differs from `team_member_occupancy` and `team_workload`, which do not cut appointments to the schedule. | Pro |
| Scheduled hours | same | `working_union_seconds_sum` | as the description marks | For one team member equal to `team_member_capacity` `scheduled_hours` when shifts do not overlap; checked on live data. For the Location higher: deleted team members and those not counted in occupancy are in. | Pro |
| Booked hours | same | `service_attended_within_schedule_seconds_sum` | as the description marks | Lower than `team_member_capacity` `booked_hours` for a period that ended: Pro counts an appointment in full and counts overlaps twice. Close by rule to `capacity_heatmap` `completed_utilized_hours`. | Pro |
| Free hours | same | `working_union_seconds_sum` minus `service_booked_within_schedule_seconds_sum` | as the description marks | Hours differ from Pro. The money estimate exists only in Pro (`revenue_leakage`). | Pro |
| Sales by team member, deleted ones included | `service_product_lines` | `money_due_amount_sum_minor`, grouped by `team_member_id`, `team_member_name` | line filters as in "Money"; for services `attendance_code = 1` | Differs from `team_member_sales`: payments from client accounts are not in it, deleted team members are kept, group events count by another rule. On the data checked the sales here were all on team members missing from `team_member_sales`. | Pro; report builder when the person wants deleted team members |
| Receptionists; who created the appointment | `appointments`, grouped by `created_user_id`, `created_user_name` | `appointments_count` | none beyond the mandatory ones | Groups by the user who created the appointment; the dataset has no role column. `receptionist_performance` counts only users with the receptionist role now. Values were not compared with Pro. | Pro |

The two measures of an occupancy row can go in one query. Divide them yourself and say: "This counts time inside the schedule, with the schedules of deleted team members. The Analytics screen counts by another rule and can show a higher number."

## Clients

| What is asked | Dataset | Measure | Filters to pin | Against Pro | Default |
|---|---|---|---|---|---|
| Came back within 30 days | `client_return_cohorts` | `returned_within_30d_sum` divided by `cohort_clients_count` | as the description marks | Cannot be compared with `client_retention`. It counts client-weeks: a client in a calendar week with an arrived visit, and whether the client came back to the same Location within 30 days. Only weeks whose 30 days have passed. | Report builder for "came back within N days" |
| New and unique clients | `appointments` | `new_clients_count`, `unique_clients_count` | none beyond the mandatory ones | `new_clients_count` was equal to `overview` `clients.new_count` on the data checked (one location, one month). `unique_clients_count` was not compared with Pro. | Pro |
| Lost clients | `appointments` | `lost_clients_count` | for clients lost in a period: `client_lost_at_local` from the first to the last day of the period, and a query period that starts at the dataset's `period_from` and ends with the period | Clients lost in a period, the question `overview` `clients.lost_count` answers: the measure with the filter on `client_lost_at_local`, the day the threshold ran out. The query period must hold the last visits, which lie a threshold earlier, so start it at `period_from`; an earlier start is rejected. It counts only losses that have happened by the build time. It matched a direct count on the data checked (two Locations, one month each); it was not compared with Pro. Without that filter the measure counts something else: clients whose last arrived visit falls in the period and who are lost at the build time. That is 0 by rule for a period that began less than the threshold before the build time and not final for one that ended less than the threshold before it; it matched a direct count by this rule (two Locations, three months). The threshold is the Location's own setting and the report builder does not return it: do not state its length. | Pro |
| Revenue by client | `service_product_lines`, grouped by `client_id` | `money_due_amount_sum_minor` | the line filters of the service or product rows in "Money" | `client_sales` also holds client-account top-ups, which are not lines here. Not compared. | Pro |
| Clients in the base, returning clients | — | — | — | No measure on production. | Pro only |
| Loyalty programme results | — | — | — | `loyalty_card_operations` holds points earned, spent, expired and changed by hand, but cannot be grouped by programme. | Pro only |

Ask when the person says "retention" and names no rule, because the two sources count different things: "Share of clients who came shortly before the period and came again in it, or share of the clients of a week who came back within 30 days?" "Shortly before" is the Location's lost-client threshold, 60 days unless the Location changed it. The first is Pro `client_retention`, the second is this dataset.

## Services and products

| What is asked | Dataset | Measure | Filters to pin | Against Pro | Default |
|---|---|---|---|---|---|
| Services: value and lines by service | `service_product_lines`, grouped by `service_id`, `service_title` | `money_due_amount_sum_minor` (after everything), `lines_count`, `manual_line_amount_sum_minor` (value after the manual discount) | service line filters, `attendance_code = 1` | Equal by rule to `service_mix_trend` `delivered_service_value`, `charge_after_loyalty` and `line_count`, except auto-paid appointments. `lines_count` is lines, not units of service. There is no service category column. Equal on the data checked (one location, one month). | Pro |
| Units of one product sold | `inventory_movements` | `delivered_stock_quantity_sum` | `movement_kind = sale_out` and one `product_id` | One product at a time; do not add different products. The same holds for `product_quantity_sum` of `service_product_lines`: products are counted in different units, so give no total of units across products, only by product or by unit, and lines and money for the total. Rows and amounts of `sale_out` also hold sales of memberships and gift cards: do not use them for goods sold. Returns are kept apart here. The sum comes back negative for sales: stock going out. On the data checked it matched `product_sales` `quantity` without the sign; give the units without the sign. | Pro `product_sales` |
| Units of one product used as consumables | `inventory_movements` | `delivered_stock_quantity_sum` | `movement_kind = consumable` and one `product_id` | Only write-offs that were carried out. Pro `service_profitability` `consumables_cost` counts write-offs on appointments in any status, so it differs. On the data checked the cost was equal, but that data had no write-offs that were not carried out, so the difference could not show. | Pro |
| Stock now, items below the stock level | `inventory_stock` | `book_balance_quantity_sum` for one product, `stock_items_count` by `stock_level_status`, `current_book_cost_value_sum_minor`, `current_book_retail_value_sum_minor` | as the description marks | Differs from `inventory_reorder_risks`: here every active product as of the build time, there only products that moved and the stock at the end of the period. Deleted and archived products are out. No stock on a past date. | Report builder for stock now; Pro for sales speed and days of cover |
| Group events: fill | `group_events` | `booked_seats_capped_sum` divided by `capacity_sum` | as the description marks | Differs from `group_event_performance` `metrics.booked`: seats above capacity are cut here, and events with unknown booked seats are out. On the data checked booked seats were equal and capacity was higher here. Fill here is over the events that were not deleted and have a capacity above zero and known booked seats, events nobody booked included. Pro leaves out an event whose bookings are all deleted, its capacity too, so fill here can be lower than in Pro where such events exist; the difference was not compared with Pro. `booked_seats_capped_sum` counts seats, not bookings: one booking can hold several seats. | Pro |
| Group events: value of bookings | `group_events` | `financial_money_due_amount_sum_minor` | as the description marks | Equal by rule to `group_event_performance` `appointment_value`. Equal on the data checked (one location, one month). It cannot share a query with the fill measures. | Pro |
| What is left on memberships and gift cards | `memberships_and_gift_cards` | `loyalty_instruments_count`, `remaining_money_sum_minor` | `lifecycle_status`, `availability_basis` and `loyalty_instrument_kind` for the count; `lifecycle_status` and `availability_basis` for the money | Pro has no such report. | Report builder only |
| Membership usage | `memberships_and_gift_cards_usage` | `used_units_sum` | as the description marks | Visits (units) written off, not the number of operations: one operation can write off several units. No measure counts operations, neither membership uses nor gift-card spends. Not compared with Pro. | Report builder |
| Visits left on memberships, by service | `membership_service_balances` | `usable_remaining_units_sum` | as the description marks; group by `service_title` and `service_category_title` together | Group by both: grouped by `service_title` alone, the units of memberships that cover a whole category land in one row with an empty title, and on one Location checked most units were there. Pro has no such report. | Report builder only |
| Loyalty points that can be spent | `loyalty_cards` | `current_spendable_balance_sum_minor` | as the description marks | Pro has no such report. | Report builder only |
| Forecast | — | — | — | — | Pro only |

Traps:
- A top of services ranks differently by `money_due_amount_sum_minor` and by `manual_line_amount_sum_minor` where many services are paid by membership, gift card or client account: money due is what is left after those payments, and on one Location checked it was under half of the value. Rank by money due for "revenue as on the screen", by `manual_line_amount_sum_minor` for "value of services rendered", and say which.
- `inventory_movements` with `movement_kind = sale_out` also holds sales of memberships and gift cards, and no column tells them from goods. For goods sold, in number or in money, do not use its rows, `sale_retail_amount_sum_minor` or `movement_cost_amount_sum_minor`; use `service_product_lines` with `position_nature = product_position_other`. At a Location that sells many memberships goods were about a tenth of the `sale_out` amount on the data checked. The row "Units of one product sold" pins one `product_id` and stays valid.
- `movements_count` on receipt movements (`movement_kind = receipt`) counts receipt lines, not receipt documents; no measure counts documents. Say "receipt lines".

Say for stock: "This is the book stock at the time the data was built, without deleted and archived products."
Say for balances: "This is the state at the time the data was built. A membership that works in several Locations shows in each of them."
Say for membership usage: "This counts units written off memberships, not the number of uses: one use can write off several units."
Say for group-event fill: "This counts booked seats against the seats of scheduled events, events nobody booked included. Deleted events, events with no capacity set and events with unknown booked seats are left out. Seats above capacity are not counted."

## Lines to say for the rows where the report builder is the default

- Products: "This counts goods only, without memberships and gift cards sold, after discounts and loyalty payments, by sale date. The Analytics screen shows N for products: it also counts memberships and gift cards sold." N is `revenue.products` of `analytics_get_overview` for the same period; give it its own `Source:` line.
- Memberships and gift cards sold: "This counts memberships and gift cards by sale date, at the price after discounts. Money received is counted apart, by payment date." For the money paid for the ones sold in these days give `totals.memberships_revenue` and `totals.gift_cards_revenue` of Pro `analytics_get_day_end_report`. The row "Payments for memberships; for gift cards" counts payments made in the period for sales of any date: do not give it as the money for these sales.
- No-shows: "This counts appointments marked as no-show and not deleted. Deleted appointments are counted apart."
- All appointments: "This counts appointments in any status without deleted ones."
