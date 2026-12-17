# Counting rules of Altegio Pro reports

Tool names are written without the prefix `analytics_get_`: `overview` is `analytics_get_overview`.
Each block: **Use** is the default field, **In** and **Out** say what it counts, **Other** lists fields with the same word and another rule, **Say** is the line for the answer, **Ask** is the only case for a question. No **Ask** line means never ask.

## Contents

- Rules for every report
- Money: Total revenue; Services revenue; Product revenue; Memberships and gift cards sold; Client-account top-ups; Average check; Money received; Revenue against the till; Appointments not paid in full; Discounts and write-offs; Margin and profit; Balances on memberships, gift cards, loyalty points and client accounts; Forecast
- Appointments: All appointments; Appointments that took place, visits; No-shows; Cancelled appointments; Waiting and confirmed; Online bookings and sources; Upcoming appointments
- Team: Occupancy; Scheduled hours; Booked hours; Idle time and lost revenue; Sales by team member; Team-member pay; Receptionists
- Clients: Clients in the base; Active clients; New clients; Returning clients; Lost clients; Retention and coming back; What a client brought; Loyalty programme results
- Services and products: Services sold; Consumables; Product units and cost; Stock and reorder; Group events

## Rules for every report

- **Dates.** Services count by the start of the appointment. Products count by sale date. Top-ups and every "money received" number count by payment date.
- **Cancelled = deleted.** The overview counts deleted appointments in `appointments.total_count` and `appointments.cancelled_count` only. Its money, client and occupancy numbers leave them out. `appointments_breakdown` leaves them out entirely.
- **Auto-paid appointment.** An appointment in waiting, confirmed or no-show status with a successful auto-payment. It is in `revenue.services`, `average_check` and `average_services_check` of the overview. It is not in `revenue.total`, not in `appointments.completed_count` and not in `daily_series`.
- **Walk-ins.** Appointments without a client card. In: revenue, appointment numbers. Out: every client number (active, new, returning, lost, clients per day).
- **Deleted team members.** In: overview revenue and appointment numbers, without `position_id` also hidden and dismissed ones. Out: `team_member_sales`, `team_member_capacity`, overview occupancy.
- **Group events.** Bookings of group events count in appointment numbers.
- **Client.** One client card of the Location. Two cards of one person are two clients. No number is merged by phone.
- **Filters.** `daily_series` and `appointments_breakdown` ignore `position_id`. With `team_member_id`, `position_id` or `created_by_user_id`, "new client" means new to that team member, position or creator. With `created_by_user_id`, overview occupancy divides that user's appointments by the whole team's schedule: do not give it as occupancy.
- **Previous period.** The same number of days right before the chosen one, not the previous calendar month. Only `overview`, `receptionist_performance` and, with `include_comparison`, `profit_and_loss_statement` return its values; other reports return at most its dates. In the overview, client numbers and the completed, pending and cancelled counts have no previous values.
- **`change_percent`.** Cut to a whole number, not rounded. `null`: the previous value was zero and the current one is not. Both zero: 0.
- **Schedule.** Reports use the schedule as it is stored now. A past day that was edited later changes old numbers.
- **Several Locations.** Every report covers one Location. For several, call it once for each with the same period. Amounts in one currency and counts of appointments, visits and items sold add up across Locations. Client numbers, averages, shares, percentages and balances do not: give them by Location.
- **Daily series.** Product sales are grouped by the Location's local sale day. Clients per day are not merged across days: do not add days to get the clients of the period.

## Money

### Total revenue
- **Use:** `overview` → `revenue.total`.
- **In:** service lines of arrived, non-deleted appointments by appointment date; all product sales by sale date, memberships and gift cards sold included; client-account top-ups by payment date. Service lines are after discounts and after payments by loyalty points, gift card, membership and client account.
- **Out:** deleted appointments; auto-paid appointments not marked as arrived. Because of them `revenue.total` can be less than services + products + top-ups.
- **Other:** `daily_series` `revenue_total` — the same parts by day. `daily_summary` `completed_sales_value` — one day, no top-ups. `client_sales` `totals.revenue` — services, products and top-ups.
- **Say:** "This counts services of appointments where the client arrived, by visit date; all product sales, memberships and gift cards among them, by sale date; and client-account top-ups, by payment date. Discounts and payments by loyalty points, gift card, membership or client account are already taken off."
- **Ask:** the person is preparing a cash or tax report and did not say which: "Earned, by visit and sale date, or received in the till, by payment date?"

### Services revenue
- **Use:** `overview` → `revenue.services`.
- **In:** service lines of arrived, non-deleted appointments and of auto-paid appointments, by appointment date, paid or not, after discounts and after payments by loyalty points, gift card, membership and client account.
- **Same rule without auto-paid appointments:** `daily_series` `revenue_services`; `service_profitability` `cash_or_card_revenue`; `service_mix_trend` `charge_after_loyalty`; `profit_and_loss_statement` `service_contribution.cash_or_card_revenue`. `cash_or_card_revenue` is earned value, not money received.
- **Other:** `daily_summary` `booked_services_value` — every non-deleted appointment of the day in any status. `service_mix_trend` `delivered_service_value` — after the manual discount, before loyalty discount, points, gift card, membership and client account. `capacity_heatmap` `revenue` — only the part of the appointment inside the schedule. `day_end_report` `totals.services_revenue` — payments for services by payment date, prepayments included.
- **Note:** in `service_mix_trend` a user who may see only their own appointments gets only those.
- **Say:** "This counts services of appointments where the client arrived, by visit date, paid or not, after discounts and after payments by loyalty points, gift card, membership or client account. Appointments with a successful auto-payment count too."

### Product revenue
- **Rule:** "products" means goods without memberships and gift cards.
- **Use:** `day_end_report` → `totals.products_revenue`: payments for products sold in the report days, without memberships and gift cards, by payment date. Use it only when `period_status` is `verified`; otherwise say that the number for goods alone is not available for this period.
- **Then add what the Analytics screen shows:** `overview` → `revenue.products`. In: every non-deleted product sale by sale date, memberships and gift cards sold included. Out: consumables written off to services; payments from client accounts.
- **Other:** `daily_series` `revenue_products` — by local sale day. `daily_summary` `product_sales_value` — one day. `product_sales` `revenue` — adds payments from client accounts; memberships and gift cards are rows there and can be told apart only by title, so it does not have to equal `overview` `revenue.products`. `client_cash_receipts` `totals.streams.products` — payments by month; a membership or gift card sold as a plain product is counted there.
- **Say:** "This counts payments for goods, without memberships and gift cards, by payment date, for goods sold in these days. The Analytics screen shows N for products: it also includes memberships and gift cards sold, and counts by sale date."

### Memberships and gift cards sold
- **Use:** `day_end_report` → `totals.memberships_count`, `totals.gift_cards_count` (sold in the report days), `totals.memberships_revenue`, `totals.gift_cards_revenue` (payments by payment date, only for those sold in the same days).
- **Whole months:** `client_cash_receipts` → `totals.streams.memberships`, `totals.streams.gift_cards` (by month: `months[].streams`): payments by payment date. A membership or gift card sold as a plain product is in `streams.products` instead.
- **Other:** `profit_and_loss_statement` `sales_revenue_by_stream.memberships` / `gift_cards` — the same as the day-end report. The overview has no field of its own: they are inside `revenue.products`. In `product_sales` they are rows with no mark.
- **Say:** "This counts memberships and gift cards sold in these days. The money is payments by payment date, only for those sold in the same days."

### Client-account top-ups
- **Use:** `client_cash_receipts` → `totals.streams.client_account_topups` (by month: `months[].streams`), whole months only.
- **Also inside:** `overview` `revenue.total`; `daily_summary` `cash_received`; `day_end_report` `takings_total`; `client_sales` revenue.
- **Say:** "This counts money put on client accounts, by payment date. Later payments from the account are not in it."

### Average check
- **Use:** `overview` → `average_check`. `daily_summary` `average_check` is the same rule for one day.
- **In:** on top, services (auto-paid appointments included), all product sales with memberships and gift cards, and client-account top-ups. Below, visits of arrived and auto-paid appointments, such appointments without a visit, and every product line of a sale document.
- **Other:** `overview` `average_services_check` — services revenue divided by visits plus arrived or auto-paid appointments that have no visit. `day_end_report` `totals.average_per_client` — payments with a named client divided by the clients of the day; `totals.average_per_appointment` — all money received divided by non-deleted appointments in any status. `client_sales` `items[].average_check` — the client's revenue divided by days with an arrived appointment, or the whole revenue when there are none. `team_member_service_matrix` `average_check` — per unit of service, not per visit.
- **Say:** "This divides services, all product sales with memberships and gift cards, and client-account top-ups by the number of checks. A check is a visit, an arrived or auto-paid appointment that has no visit, or one product line of a sale."
- If the person compares it with revenue per visit, give `average_services_check` too and name the difference.

### Money received
- **Use, days:** `day_end_report` → `takings_total`, `takings_by_account[]`. In: payments for services of any appointment, miscellaneous income, client-account top-ups, and payments for products, memberships and gift cards sold in the same days. Out: penalties, the Location's own income items, payments for products sold on other days.
- **Use, whole months:** `client_cash_receipts` → `totals.classified_client_cash_net`, split in `totals.streams.*`; by month the same fields in `months[]`. In: money from clients in the standard income items: services, products, memberships, gift cards, client-account top-ups, miscellaneous income, penalties. Out: the Location's own income items, cancelled transactions.
- **All posted income, not only from clients:** `client_cash_receipts` → `totals.posted_income_net`. It adds the Location's own active income items (`unclassified_posted_income_net`). Out: cancelled transactions, transfers between accounts, transactions in deleted own income items. The same number: `profit_and_loss_statement` `operating_ledger.income_total`; `cash_flow_breakdown` inflow for the same period.
- **Other:** `daily_summary` `cash_received` — every positive transaction of the day in any income item, without transfers; it can be up to one hour old. `cash_flow_breakdown` `inflow`, `outflow`, `net_movement` — by day, without transfers; account columns and account-type columns overlap, do not add both. `client_payer_cohorts` — payments for services, products, miscellaneous income and top-ups by client; memberships, gift cards and penalties are not in it.
- **Refunds:** there are no negative refund rows. A refunded or deleted payment is cancelled and leaves its month, so numbers for past months can change.
- **Day-end date:** use the numbers of `day_end_report` only when `period_status` is `verified`. `clamped` means it returned other dates than requested, today instead of the past; `unverified` means it returned no numbers. Tell the person and do not give such numbers as the requested period's.
- **Say, days:** "This counts money by payment date, prepayments and client-account top-ups included. Payments for products, memberships and gift cards are in only when the sale was in the same days; penalties are not in."
- **Say, whole months:** "This counts money from clients by payment date, prepayments included: payments for services, products, memberships and gift cards, client-account top-ups, miscellaneous income and penalties. A refund cancels the payment, so numbers for past months can change."

### Revenue against the till
- Revenue counts by visit and sale date. Money received counts by payment date.
- Revenue is already after discounts and after payments by loyalty points, gift card, membership and client account. Do not explain the gap by discounts or write-offs.
- The gap is: appointments where the client arrived that are not marked as paid in full (`revenue_leakage` → the `categories[]` item with `key: completed_but_not_marked_paid` → `observed_count`); payments on other dates (prepayments for later visits, debts paid later); income items other than visits and products, which only the money numbers hold.
- `takings_by_account` plus `write_offs` of the day-end report do not add up to `revenue.total`. Do not present them as a balance.

### Appointments not paid in full
- **Use:** `revenue_leakage` → the `categories[]` item with `key: completed_but_not_marked_paid`: `observed_count` is arrived appointments not marked as paid in full, partly paid ones included; `estimated_opportunity_amount` is their full value, not the unpaid part.
- **Limit:** `revenue_leakage` reads at most 3,000 appointments of the period. Use its counts only when `coverage.complete` is true. If it is false, say that the report did not read every appointment and give no count.
- **Say:** "This counts appointments where the client arrived that are not marked as paid in full. The amount is the full value of these appointments, not the debt."

### Discounts and write-offs
- Three reports use three rules. Use one and name it. Do not compare them.
- **Use:** `service_profitability` → `payments`: `discount` (loyalty-program and manual discounts), `loyalty_points`, `memberships`, `gift_cards`, `client_accounts`; arrived and auto-paid appointments.
- **Other:** `day_end_report` `write_offs[]` — discount from the list price on appointments in any status, loyalty points, loyalty-program discounts, gift cards; payments by membership and from client accounts are not listed. `daily_summary` `discounts_value` — list price minus the charged value over every non-deleted appointment of the day and the day's product sales, so payments by points, membership, gift card and client account are inside. `revenue_leakage` → the `categories[]` item with `key: discounts` → `observed_amount` — the same, deleted appointments included; the item with `key: loyalty_write_offs` says "not available" although loyalty is already inside `discounts`.
- **Say:** "This counts manual and loyalty-program discounts. Payments by loyalty points, gift cards, memberships and client accounts are shown apart. Services of appointments where the client arrived."

### Margin and profit
- **Use:** `profit_and_loss_statement` → `operating_ledger.tracked_operating_result`: posted income minus posted expenses, by payment date. `gross_result` and `net_profit` are always `null`: never call a number net profit.
- **Other:** `service_profitability` `contribution_result` (the same in `profit_and_loss_statement` `service_contribution`) — earned service value plus payments from client accounts, minus consumables and team-member compensation; payments by points, gift card and membership are not added back. `product_sales` `total_markup`, `markup_percent` — revenue minus today's unit cost times quantity; the percent is over cost, not a margin on revenue.
- **Say:** "This is a cash result: posted income minus posted expenses. It is not profit: prepayments and top-ups count as income on the day they were paid."

### Balances on memberships, gift cards, loyalty points and client accounts
- Pro has no report for what is left on them. Say so.
- `client_visit_stats` `client_account_balance` is paid minus spent with the opening balance of the card. It is not the balance of the client account.

### Forecast
- **Use:** `forecast`. The forecast values come from an outside model.
- The headline actuals next to it run from the forecast's prediction date to today or the period end, whichever is earlier, not from the period start. The `by_period` actuals are monthly sums over the whole period.
- **Say:** "This is a forecast of an outside model. The actual next to it is counted from the forecast date, not from the start of the period."

## Appointments

### All appointments
- **Use:** `appointments_breakdown` → `total_count`: non-deleted appointments in any status. Deleted = `overview` `appointments.total_count` minus this number.
- **Other:** `overview` `appointments.total_count` and `daily_series` `appointments_total` — deleted included. `day_end_report` `totals.appointments_count` — non-deleted, any status. `team_member_capacity` `items[].appointments_count` — returned only when the period reaches today.
- **Say:** "This counts appointments in any status without deleted ones. N more were deleted."

### Appointments that took place, visits
- **Use:** `overview` → `appointments.completed_count`: arrived, non-deleted appointments. `completed_percent` is a share of all appointments, deleted included.
- **Other, "visit" has four units:** `client_visit_stats` `successful_visits_count` — one client's lifetime visits in waiting, confirmed or arrived status, upcoming ones included. `client_sales` `items[].visits_count` — days with an arrived appointment. `client_reactivation_candidates` `visit_count` — lifetime arrived visits. `receptionist_performance` `appointments_closed` — arrived appointments a receptionist created.
- **Say:** "This counts appointments marked as arrived, without deleted ones. One visit can hold several appointments."

### No-shows
- **Use:** `appointments_breakdown` with `group_by: visit_status` → the `no_show` slice. The same rule: `revenue_leakage` → the `categories[]` item with `key: no_show_appointments` → `observed_count`; use it only when `coverage.complete` is true.
- **Other:** `overview` has no no-show field: they are inside `appointments.cancelled_count`. `daily_series` `occupancy_no_show_percent` — share of scheduled time taken by non-deleted no-show appointments. `client_visit_stats` `failed_visits_count` — one client's lifetime no-shows, deleted appointments included.
- **Say:** "This counts appointments marked as no-show and not deleted."

### Cancelled appointments
- **Use:** `overview` `appointments.total_count` minus `appointments_breakdown` `total_count`, for the same period and the same `team_member_id`: deleted appointments in any status. Give no-shows next to it as a second number.
- Do not subtract with `position_id`: the breakdown ignores it. Then give `overview` `appointments.cancelled_count` and say it is cancelled and no-shows together.
- By its rule, `overview` `appointments.cancelled_count` is these cancelled appointments plus the no-shows.
- **Second source:** `revenue_leakage` → the `categories[]` item with `key: cancelled_appointments` → `observed_count` counts deleted appointments alone, but it reads at most 3,000 appointments of the period: use it only when `coverage.complete` is true.
- **Other:** `appointments_breakdown` never has a cancelled slice. `capacity_heatmap` `cancelled_appointments_count` — deleted appointments that start in an hour with a schedule.
- **Say:** "Cancelled means deleted appointments: N. No-shows are counted apart: M. The Analytics screen shows both as one number."

### Waiting and confirmed
- **Use:** `overview` → `appointments.pending_count`: non-deleted appointments in waiting or confirmed status.
- **Say:** "This counts appointments not marked as arrived or no-show, past ones that nobody marked included."

### Online bookings and sources
- **Use:** `appointments_breakdown` with `group_by: source`: non-deleted appointments by who created them.
- **Other:** `daily_series` `appointments_online` — deleted appointments included.
- **Say:** "This counts appointments without deleted ones. A booking form with its own title can land in 'other'."

### Upcoming appointments
- **Use:** `team_member_capacity` → `items[].upcoming_appointments_count`: non-deleted appointments in any status dated after the end of the chosen period, with no upper limit. `team_member_sales` `items[].upcoming_appointments_revenue` — the value of these appointments.
- **Say:** "This counts appointments after the end of the chosen period, not after today."

## Team

### Occupancy
- **Use, period that ended:** `overview` → `occupancy_percent`. Time of arrived, non-deleted appointments that start inside the schedule, divided by scheduled time. Waiting, confirmed and no-show time is out. Team: not deleted and with the "count in occupancy" setting; hidden and dismissed ones are in. A group event counts once per team member and event.
- **Use, period that reaches today or later:** `team_member_capacity` → `totals.occupancy_percent`. It then counts every appointment that is not cancelled, inside the schedule, never above 100 %.
- **Same rule as the overview, other team:** `daily_series` `occupancy_percent` and `daily_summary` `average_workload_source_value` (a percent) take every non-deleted team member and ignore the "count in occupancy" setting.
- **Other rules:** `team_member_occupancy` and `team_workload` `booked_share` — every non-deleted appointment in any status, not cut to the schedule; can go above 100 % (`booked_share` is a ratio, above 1); team members not deleted and not dismissed. `team_member_capacity` for a period that ended — full length of arrived appointments that start inside the schedule, overlaps counted twice; can go above 100 %. `capacity_heatmap` `occupancy_percent` — booked time inside the schedule, never above 100 %.
- Compare occupancy only inside one tool, and only between periods counted by one rule: `team_member_capacity` changes its rule when the period reaches today. For a period that ended against one that reaches today give both numbers without a change in percent.
- **Say:** "This counts the share of scheduled working time taken by appointments where the client arrived. Deleted team members and those not counted in occupancy are left out."
- **Ask:** the period ended and the person's words point to bookings ("how booked", "how full"): "By clients who arrived, as on the Analytics screen, or by everything booked, with no-shows?" For "everything booked" use `team_workload`: it returns the booked share for each day, not one number for the period. Give the days, do not average them, and say: "This counts every appointment that is not deleted, no-shows included."

### Scheduled hours
- **Use:** `team_member_capacity` → `items[].scheduled_hours`. Team members not deleted and with the "count in occupancy" setting; dismissed ones only when dismissed after the period start. `worked_days` counts days with any schedule row.
- **Other:** `capacity_heatmap` `scheduled_hours`.
- **Say:** "This counts scheduled hours of team members who are counted in occupancy. Deleted team members are left out."

### Booked hours
- **Use:** `team_member_capacity` → `items[].booked_hours`. Period that ended: full length of arrived appointments that start inside the schedule, overlaps counted twice, a group event once. Period that reaches today: every appointment that is not cancelled, inside the schedule.
- **Other:** `capacity_heatmap` `booked_hours` — every non-deleted appointment in any status and every group event, inside the schedule; `completed_utilized_hours` — arrived appointments inside the schedule. `team_member_sales` `items[].worked_hours` — time of arrived appointments that start inside the schedule, not hours worked.
- **Say, period that ended:** "This counts the time of appointments where the client arrived and that started in working time. An appointment counts in full even when it ran past the schedule."

### Idle time and lost revenue
- **Use:** `revenue_leakage` → the `categories[]` item with `key: scheduled_but_unbooked_capacity`: `opportunity_capacity_hours` is scheduled time minus booked time; `estimated_opportunity_amount` is idle hours times the average revenue per hour of arrived appointments.
- **Other:** `team_member_capacity` `items[].idle_hours` — scheduled minus booked; for a period that ended it can be below zero. `capacity_heatmap` `idle_hours`.
- **Say:** "This is an estimate: free scheduled hours times the average revenue per hour of appointments where the client arrived. It is a guide, not money lost."

### Sales by team member
- **Use:** `team_member_sales` → `items[].revenue`: services of arrived appointments, products the person sold and payments from client accounts for them. It is `null` with any service or product filter.
- **Out:** deleted team members and those dismissed before the period start; their sales are left out of the totals too. Sales without a team member and client-account top-ups are not in the table either, so it adds up to less than total revenue. `totals.revenue` leaves out payments from client accounts, so `revenue_share_percent` can add up to more than 100 %.
- **Other:** `items[].services_rendered_count` — units, a group event counts as 1. `items[].products_count` — sale lines, not units. `team_member_service_matrix` `revenue` — services by team member and service. `receptionist_performance` `revenue` — by who created the appointment, not who did the work.
- **Say:** "This counts services of appointments where the client arrived and products each person sold, with payments from client accounts. The table adds up to less than total revenue: it has no deleted team members, none dismissed before the period, no sales without a team member and no client-account top-ups. Its total also leaves out payments from client accounts."

### Team-member pay
- **Use:** `service_profitability` → `team_member_compensation`: pay for appointments from confirmed payroll calculations, by service. It is 0 until a calculation is confirmed. Pay that was paid out is an expense in `profit_and_loss_statement` `operating_ledger`.
- **Say:** "This counts pay for appointments from confirmed payroll calculations only."

### Receptionists
- **Use:** `receptionist_performance`. A receptionist is a user of the Location with the receptionist role now; owners, managers and online booking are not counted. The role is checked only when `created_by_user_id` is not given.
- `clients_booked` — clients are counted per creation day and added over days: a client booked on three days counts three times. No-shows and appointments dated before the day they were created are out.
- `appointments_closed` — arrived, non-deleted appointments that a receptionist created. Payment is not checked, nor who marked the visit.
- `rebooked_after_visit` — of every client with an arrived appointment in the period, the share for whom a receptionist created, on the visit day, an appointment on a later day.
- **Say:** "This counts appointments created by users with the receptionist role. Who closed the visit is not checked."

## Clients

### Clients in the base
- **Use:** `overview` → `clients.total_in_base`: every non-deleted client card as of now. The period and the filters do not change it.
- **Say:** "This counts all client cards that are not deleted as of today, whatever the period."

### Active clients
- **Use:** `overview` → `clients.active_count`: client cards with an arrived, non-deleted appointment in the period. It equals new + returning. Walk-ins and deleted cards are out.
- **Other:** `daily_series` `clients_total` — per day, not merged across days. `daily_summary` `clients_with_appointments_count` — clients with a non-deleted appointment of the day in any status. `day_end_report` `totals.clients_count` — clients with an appointment in any status, a product operation or a top-up. `client_retention` `clients_count` — clients of one team member.
- **Say:** "This counts different clients, by client card, who came at least once in the period."

### New clients
- **Use:** `overview` → `clients.new_count`: came in the period and had no arrived appointment before it, at any date. `new_percent` is a share of active clients.
- **Other:** `daily_series` `clients_new` — checks the whole Location's history whatever the filter; `appointments_from_new_clients` — clients with exactly one appointment in the Location's history that is linked to a visit, not deleted and not a no-show, upcoming ones included. `client_retention` `new_clients_count` — new to that team member. `loyalty_program_results` `clients.new` — no arrived or confirmed appointment and no product purchase before the period.
- **Say:** "This counts clients whose first visit to this Location ever fell in the period, by client card. Walk-ins are not counted." With a filter the overview checks earlier arrived appointments under the same filter: with `team_member_id` the client is new to that team member, with `position_id` new to the team members of that position, with `created_by_user_id` the client has no earlier arrived appointment created by that user, who may not have served them. Say which, and do not give those numbers as a split of the Location's number.

### Returning clients
- **Use:** `overview` → `clients.returning_count`: came in the period and had an arrived appointment before it, however long ago. `returning_percent` is a share of active clients.
- **Other:** `daily_series` `clients_returning` — the day's clients minus the day's new clients. `client_retention` `returning_clients_count` — the team member's clients minus those new to them.
- **Say:** "This counts clients who came in the period and had a visit here before it, however long ago."

### Lost clients
- **Use:** `overview` → `clients.lost_count`: clients whose latest arrived appointment ever falls between the period start and the period end, both moved back by the Location's lost-client threshold (60 days unless the Location changed it). These are the clients who crossed the threshold in the period, not everyone absent longer than it. `lost_percent` is a share of the whole base.
- In a period that has not ended, clients whose threshold runs out later in it are already counted.
- **Other:** `client_reactivation_candidates` — clients with enough arrived appointments up to a cutoff date and none after it: use it for a list. `loyalty_program_results` `clients.*.lost_count` — programme members with no later event.
- **Say:** "This counts clients whose lost-client threshold, 60 days unless the Location changed it, ran out in this period with no new visit. It is not everyone who stopped coming." Period not ended: add "Some of them may still come."

### Retention and coming back
- **Use:** `client_retention` → `totals.clients_eligible_for_return_count`, `totals.clients_returned_count`, `totals.retention_percent` for the Location; the same fields in `items[]` by team member. Eligible are the team member's clients who came in the threshold days before the period (`lost_threshold_days`). Returned are those of them who came in the period to the same team member; in `totals`, to anyone.
- **Other "came back":** `loyalty_program_results` `clients.*.returned_count` — any later event with no end date, with or without the programme. `receptionist_performance` `rebooked_after_visit` — booked again on the visit day.
- Pro has no "came back within N days" figure. Say so.
- **Say:** "This counts clients who came in the lost-client threshold days before the period, and how many of them came again in the period."

### What a client brought
- **Use:** `client_sales` → `items[].revenue`: services of arrived appointments, product sales and client-account top-ups in the period, by visit and sale date.
- **Other, lifetime:** `client_visit_stats` `spent_total`, `paid_total`. `client_reactivation_candidates` `total_spent` — spend stored on the card plus services of arrived appointments and product sales, memberships and gift cards included, with payments from the client account added back; top-ups are not in it.
- **Other, money received:** `client_payer_cohorts` — payments for services, products, miscellaneous income and top-ups by payment date, whole months; memberships, gift cards and penalties are not in it.
- **Say:** "This counts services of appointments where the client arrived, the client's purchases and top-ups of the client account, by visit and sale date."

### Loyalty programme results
- **Use:** `loyalty_program_results`. A member is a client with a programme operation linked to a visit or a separate sale in the period. `visits_by_day` counts visits, not clients. There are no previous-period values.
- By team member, the `new`, `returning` and `total` blocks hold the same numbers. Do not present them as a split.
- **Say:** "A member is a client with a programme operation in the period. 'Returned' means any later visit or purchase, at any time, with or without the programme."

## Services and products

### Services sold
- **Use:** `service_profitability` → `services_rendered_count` (units of service on arrived appointments), `cash_or_card_revenue` (earned value after all discounts and loyalty payments, not money received), `revenue_share_percent` (share of all services).
- **Other:** `service_mix_trend` `line_count` — service lines, not units; `appointment_count`; `client_count` — clients with a card, walk-ins not counted. The category in `service_mix_trend` and `client_service_penetration` is today's category of the service, not the one on the visit date. `client_service_penetration` `penetration_percent` — share of clients with an arrived appointment who had the target service, category or resource.
- **Say:** "This counts appointments where the client arrived. The amount is after all discounts and loyalty payments. 'Rendered' is in units of the service."

### Consumables
- **Use:** `service_profitability` → `consumables_cost`: materials written off to appointments in any status, no-shows included, at the unit cost stored on the write-off, by write-off date.
- **Other:** `inventory_reorder_risks` `units_sold` — sales plus consumables.
- **Say:** "This counts materials written off to appointments at the cost stored on the write-off. Appointments the client missed are included."

### Product units and cost
- **Use:** `product_sales` → `quantity` (memberships and gift cards are inside; consumables are not), `total_cost` (today's unit cost times quantity, not the cost on the sale date).
- **Other:** `team_member_sales` `items[].products_count` — sale lines, not units. `day_end_report` `totals.products_count` — units without memberships and gift cards. `inventory_reorder_risks` `units_sold` — sales plus consumables.
- `supplier_id: 0` in `product_sales` returns all suppliers, not products without a supplier.
- **Say:** "This counts units sold, memberships and gift cards included. Cost is at today's purchase price, not the price on the sale date."

### Stock and reorder
- **Use:** `inventory_reorder_risks`. It lists only products that moved in the period. `current_stock` is the stock at the end of the period. `units_sold` is sales plus consumables; `average_daily_sales` divides it by the days of the period, both ends counted.
- For products whose consumable unit differs from the sale unit, days of cover, velocity, risk and reorder quantity are not returned.
- **Say:** "This lists only products that moved in the period. Sales include materials used for services. Stock is as of the end of the period."

### Group events
- **Use:** `group_event_performance` → `booked_participants` (seats of non-deleted bookings in any status), `attended_clients` (seats of bookings marked as arrived), `fully_paid_clients` (seats of bookings paid exactly in full), `appointment_value` (value of every non-deleted booking in any status, paid or not; not money received), `metrics.booked` (booked seats over capacity).
- An event whose bookings are all deleted is left out of the fill, attendance and payment metrics, its capacity too.
- **Say:** "Fill is booked seats over capacity, without deleted bookings. Attended is the seats of bookings marked as arrived."
