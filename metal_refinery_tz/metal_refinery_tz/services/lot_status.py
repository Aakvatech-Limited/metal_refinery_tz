"""Keep Metal Lot status in step with refining allocations and bar registration."""
from decimal import Decimal

import frappe
from frappe import _

from metal_refinery_tz.metal_refinery_tz.services.metal_math import decimal

AVAILABLE = "Available"
PARTLY_CONSUMED = "Partly Consumed"
CONSUMED = "Consumed"
BARRED = "Barred"

WEIGHT_TOLERANCE = Decimal("0.000001")


def refresh_lot_status(lot_name):
    lot = frappe.db.get_value(
        "Metal Lot", lot_name,
        ["name", "initial_weight", "metal_type", "source_refining_batch", "source_output_row"],
        as_dict=True,
    )
    if lot:
        frappe.db.set_value("Metal Lot", lot.name, "status", lot_status(lot),
                            update_modified=False)


def refresh_batch_inputs(batch):
    for row in batch.inputs:
        refresh_lot_status(row.metal_lot)


def refresh_finished_lots(batch_name, metal_type):
    """Bars turn the finished lots of their metal into bullion."""
    rows = frappe.get_all(
        "Refining Batch Output",
        filters={"parent": batch_name, "output_type": "Finished Metal", "metal_type": metal_type},
        pluck="output_lot",
    )
    for lot_name in filter(None, rows):
        refresh_lot_status(lot_name)


def lot_status(lot):
    if is_barred(lot):
        return BARRED
    allocated = submitted_allocation(lot.name)
    if allocated <= 0:
        return AVAILABLE
    if allocated >= decimal(lot.initial_weight) - WEIGHT_TOLERANCE:
        return CONSUMED
    return PARTLY_CONSUMED


def remaining_weight(lot_name, exclude_batch=None):
    initial = decimal(frappe.db.get_value("Metal Lot", lot_name, "initial_weight"))
    return initial - submitted_allocation(lot_name, exclude_batch)


def submitted_allocation(lot_name, exclude_batch=None):
    # Child rows carry their parent's docstatus.
    rows = frappe.get_all(
        "Refining Batch Input",
        filters={"metal_lot": lot_name, "docstatus": 1},
        fields=["parent", "input_weight"],
    )
    return sum(
        (decimal(row.input_weight) for row in rows if row.parent != exclude_batch),
        Decimal(0),
    )


def is_barred(lot):
    if not lot.source_refining_batch:
        return False
    output_type = frappe.db.get_value("Refining Batch Output", lot.source_output_row, "output_type")
    return output_type == "Finished Metal" and bool(frappe.db.exists(
        "Metal Bar Register",
        {"refining_batch": lot.source_refining_batch, "metal_type": lot.metal_type},
    ))


def block_barred_input(lot):
    if lot.status == BARRED:
        frappe.throw(_("Lot {0} is already registered as bars and cannot be refined again")
                     .format(lot.name))
