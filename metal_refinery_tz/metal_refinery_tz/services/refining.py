"""Batch metal balance and ownership validation without automatic stock postings."""
from collections import defaultdict
from decimal import Decimal

import frappe
from frappe import _

from metal_refinery_tz.metal_refinery_tz.services.lot_status import (
    WEIGHT_TOLERANCE, block_barred_input, remaining_weight,
)
from metal_refinery_tz.metal_refinery_tz.services.metal_math import (
    decimal, fine, positive, weight,
)

PROCESS_LOSS = "Process Loss"


def calculate_batch(doc):
    if not doc.inputs:
        frappe.throw(_("Refining batch requires at least one input lot"))
    if doc.docstatus == 1:
        lot_table = frappe.qb.DocType("Metal Lot")
        for name in sorted({row.metal_lot for row in doc.inputs if row.metal_lot}):
            frappe.qb.from_(lot_table).select(lot_table.name).where(
                lot_table.name == name
            ).for_update().run()
    input_totals = defaultdict(lambda: Decimal(0))
    output_totals = defaultdict(lambda: Decimal(0))
    declared_loss = Decimal(0)
    seen = set()
    for row in doc.inputs:
        if row.metal_lot in seen:
            frappe.throw(_("A metal lot must occur only once per refining batch"))
        seen.add(row.metal_lot)
        lot = frappe.get_doc("Metal Lot", row.metal_lot)
        block_barred_input(lot)
        if lot.company != doc.company or lot.metal_type != row.metal_type:
            frappe.throw(_("Input lot company or metal does not match"))
        if lot.metal_type != doc.metal_type or lot.ownership != doc.ownership:
            frappe.throw(_("Mixed ownership or mixed metals are not supported in this release"))
        if lot.uom != doc.weight_uom or row.uom != doc.weight_uom:
            frappe.throw(_("All input weights must use the batch UOM"))
        positive(row.input_weight, _("Input weight"))
        if decimal(row.input_weight) > decimal(lot.initial_weight):
            frappe.throw(_("Input weight exceeds lot initial weight"))
        row.fine_weight = float(fine(row.input_weight, row.purity_percent))
        input_totals[row.metal_type] += decimal(row.fine_weight)
    for row in doc.outputs or []:
        if row.uom != doc.weight_uom:
            frappe.throw(_("Output weight UOM must match the batch"))
        row.fine_weight = float(fine(row.weight, row.purity_percent))
        if row.metal_type != doc.metal_type:
            continue
        # A declared loss is not recovered metal; it must not shrink the variance.
        if row.output_type == PROCESS_LOSS:
            declared_loss += decimal(row.fine_weight)
        else:
            output_totals[row.metal_type] += decimal(row.fine_weight)
    doc.input_fine_weight = float(weight(sum(input_totals.values(), Decimal(0))))
    doc.output_fine_weight = float(weight(sum(output_totals.values(), Decimal(0))))
    doc.declared_loss_fine_weight = float(weight(declared_loss))
    doc.unaccounted_fine_weight = provisional_unaccounted(doc)
    if doc.docstatus == 1 and not doc.outputs:
        frappe.throw(_("A submitted refining batch requires recorded output, loss or WIP rows"))
    # Inputs can be allocated across batches, but never beyond available source lot weight.
    if doc.docstatus == 1:
        for row in doc.inputs:
            available = remaining_weight(row.metal_lot, exclude_batch=doc.name)
            if decimal(row.input_weight) > available + WEIGHT_TOLERANCE:
                frappe.throw(_("Submitted batch allocations exceed initial lot weight: {0}").format(row.metal_lot))


def provisional_unaccounted(batch):
    """Input less recovered output, before the final assay is reconciled."""
    return float(weight(decimal(batch.input_fine_weight) - decimal(batch.output_fine_weight)))
