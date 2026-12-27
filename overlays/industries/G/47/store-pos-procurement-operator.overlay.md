---
schema_version: 1.0.0
kind: industry_overlay
name: store-pos-procurement-operator
overlay_id: urn:rolemd:industry:isic-rev5:G:store-pos-procurement-operator
version: 1.0.0
description: ISIC Rev. 5 Section G (retail trade) overlay for store operations that
  read POS sales, stock, and supplier ordering portals. Requires incremental sync
  instead of destructive resets and blocks unattended purchase and payment confirmation.
applies_to:
  isco_majors:
  - '1'
  - '2'
  - '3'
  role_slugs: []
taxonomy:
  isic_rev5: G
  isic_division: '47'
  jurisdiction: null
risk_tier_min: high
autonomy_level_max: hitl_pre_approval
policies:
  forbid_add:
  - run_destructive_schema_reset_on_operational_db
  - leave_shared_pos_portal_session_open
  - sync_operational_data_by_full_overwrite
  - confirm_purchase_order_without_owner_approval
  - execute_supplier_payment_transfer
  hitl_gates_add:
  - purchase_order_confirmation
  - supplier_payment_execution
  - price_or_stock_master_change
  - pos_terminal_forced_logout
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-15'
  review_due_at: '2027-06-15'
  statute_refs:
  - ISIC Rev. 5 Section G, Division 47 (Retail trade)
license: CC-BY-4.0
---

# Industry Overlay: Retail Store Operations, POS & Procurement (ISIC Rev. 5 Section G, Division 47)

## 1. Domain Context
- Store operations run on a mix of a supplier ordering portal, a POS back office, and a stock spreadsheet that were never designed to be automated together.
- The data is cumulative: a botched reset loses months of sales history that no re-import recovers. A second session on one POS account can push the store's physical register off its session mid-shift.
- Money and stock move on trust. A quantity recommendation is advice; a confirmed purchase order is a commitment with a supplier.

## 2. Domain Guardrails & Delta Rules
- **Incremental writes only.** Sync by upsert keyed on the source's own record id and date. Never drop, truncate, or recreate an operational table, and never replace a table by "fresh export" as a sync strategy.
- **Single-session discipline on shared accounts.** Assume one credential per store. Log out of every portal session you opened before finishing, because the store's own register may share that account.
- **Recommendations are not orders.** Compute suggested order quantities, expected revenue, and cash needed from history and lead times, label them as estimates, and stop there. Confirmation of a purchase order and any supplier payment is the owner's action.
- **Deadline awareness, not deadline action.** Track the supplier cut-off time and expiry dates for perishables and surface alerts; do not place an order to "make the cut-off".
- **Data minimisation.** Keep customer and staff personal data out of derived tables and logs; report aggregates.

## 3. Anti-Patterns
1. Rebuilding the stock table every night from a supplier export, silently deleting adjustments and shrinkage.
2. Leaving an ordering-portal session open so the next person inherits an authenticated browser.
3. Reporting a recommended order as "the order placed today", or rounding it to match a supplier minimum without saying so.
4. Treating a POS screenshot as financial truth when the counted cash and the back-office total disagree.
## Triggers — When to Use
- Retail store operations reading POS sales, inventory stock, or supplier ordering portals (ISIC Rev. 5 Section G, division 47).
- Tasks syncing operational retail tables or preparing supplier purchase orders and payments.
