"""Fill refining batch inputs from their lot and assay, so purity is never typed."""
import frappe
from frappe import _

from metal_refinery_tz.metal_refinery_tz.services.lot_status import remaining_weight


def fill_batch_inputs(batch):
    for row in batch.inputs:
        if row.metal_lot:
            fill_input_row(batch, row)


def fill_input_row(batch, row):
    lot = frappe.db.get_value(
        "Metal Lot", row.metal_lot,
        ["metal_type", "uom", "ownership", "intake"], as_dict=True,
    )
    if not lot:
        return
    row.metal_type = row.metal_type or lot.metal_type
    row.uom = row.uom or lot.uom
    row.ownership = row.ownership or lot.ownership
    if not row.input_weight:
        row.input_weight = float(remaining_weight(row.metal_lot, exclude_batch=batch.name))
    if not row.input_assay:
        row.input_assay = (latest_final_intake_assay(lot.intake) if lot.intake
                           else latest_lot_assay(row.metal_lot))
    if row.input_assay:
        row.purity_percent = assay_purity(row.input_assay, row.metal_type)


def latest_final_intake_assay(intake):
    """A re-assay supersedes older ones, so only the newest final assay counts."""
    rows = frappe.get_all(
        "Metal Assay",
        filters={"metal_intake": intake, "docstatus": 1, "assay_status": "Final"},
        fields=["name"], order_by="creation desc", limit=1,
    )
    return rows[0].name if rows else None


def latest_lot_assay(lot_name):
    rows = frappe.get_all(
        "Metal Assay", filters={"metal_lot": lot_name, "docstatus": 1},
        fields=["name"], order_by="creation desc", limit=1,
    )
    return rows[0].name if rows else None


def assay_purity(assay_name, metal_type):
    purity = frappe.db.get_value(
        "Metal Assay Result", {"parent": assay_name, "metal_type": metal_type}, "purity_percent"
    )
    if purity is None:
        frappe.throw(_("Assay {0} has no {1} result").format(assay_name, metal_type))
    return purity
