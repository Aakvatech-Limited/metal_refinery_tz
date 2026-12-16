"""Backfill lot status, refined lot owner type and batch totals without declared loss."""
from decimal import Decimal

import frappe

from metal_refinery_tz.metal_refinery_tz.services.lot_status import refresh_lot_status
from metal_refinery_tz.metal_refinery_tz.services.metal_math import decimal, weight


def execute():
    for name in frappe.get_all("Metal Lot", pluck="name"):
        refresh_lot_status(name)
    frappe.db.set_value(
        "Metal Lot",
        {"source_refining_batch": ("is", "set"), "ownership": "Company Owned"},
        {"owner_party_type": None, "owner_party": None},
        update_modified=False,
    )
    for name in frappe.get_all("Refining Batch", filters={"docstatus": 1}, pluck="name"):
        update_batch_totals(frappe.get_doc("Refining Batch", name))


def update_batch_totals(batch):
    recovered = declared = Decimal(0)
    for row in batch.outputs:
        if row.metal_type != batch.metal_type:
            continue
        if row.output_type == "Process Loss":
            declared += decimal(row.fine_weight)
        else:
            recovered += decimal(row.fine_weight)
    variance = frappe.db.get_value(
        "Refining Batch Reconciliation", {"refining_batch": batch.name, "docstatus": 1},
        "variance_fine_weight",
    )
    unaccounted = decimal(variance) if variance is not None else decimal(batch.input_fine_weight) - recovered
    frappe.db.set_value("Refining Batch", batch.name, {
        "output_fine_weight": float(weight(recovered)),
        "declared_loss_fine_weight": float(weight(declared)),
        "unaccounted_fine_weight": float(weight(unaccounted)),
    }, update_modified=False)
