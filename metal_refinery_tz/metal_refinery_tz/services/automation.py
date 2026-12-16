"""Create the next draft documents so users do not start each step by hand."""
import frappe
from frappe import _

from metal_refinery_tz.metal_refinery_tz.services.reconciliation import is_over_tolerance
from metal_refinery_tz.metal_refinery_tz.services.refining_rounds import latest_assay

RECONCILIATION = "Refining Batch Reconciliation"


def on_output_assay_submit(assay):
    """The last final assay of a batch's finished metal opens its reconciliation."""
    if not assay.metal_lot or assay.assay_status != "Final":
        return
    batch_name = frappe.db.get_value("Metal Lot", assay.metal_lot, "source_refining_batch")
    if not batch_name or not ready_for_reconciliation(batch_name):
        return
    if frappe.db.exists(RECONCILIATION, {"refining_batch": batch_name, "docstatus": ("<", 2)}):
        return
    frappe.db.savepoint("auto_reconciliation")
    try:
        reconciliation = create_reconciliation_draft(batch_name)
    except frappe.ValidationError as error:
        # The assay is valid on its own; a failed follow-up must not block it.
        frappe.db.rollback(save_point="auto_reconciliation")
        frappe.msgprint(_("Reconciliation draft was not created: {0}").format(error),
                        indicator="orange")
        return
    frappe.msgprint(_("Draft {0} {1} created for batch {2}").format(
        RECONCILIATION, frappe.utils.get_link_to_form(RECONCILIATION, reconciliation.name),
        batch_name), indicator="green")


def ready_for_reconciliation(batch_name):
    batch = frappe.get_doc("Refining Batch", batch_name)
    finished = [row for row in batch.outputs if row.output_type == "Finished Metal"]
    return batch.docstatus == 1 and bool(finished) and all(
        row.output_lot and latest_assay(row.output_lot, final_only=True) for row in finished
    )


def create_reconciliation_draft(batch_name):
    batch = frappe.get_doc("Refining Batch", batch_name)
    reconciliation = frappe.get_doc({
        "doctype": RECONCILIATION,
        "refining_batch": batch.name,
        "company": batch.company,
        "metal_type": batch.metal_type,
    }).insert(ignore_permissions=True)
    if is_over_tolerance(reconciliation):
        exception = create_variance_exception(batch, reconciliation)
        reconciliation.db_set("approved_exception", exception.name)
    return reconciliation


def create_variance_exception(batch, reconciliation):
    return frappe.get_doc({
        "doctype": "Metal Exception",
        "company": batch.company,
        "exception_type": "Refining Variance",
        "reference_doctype": "Refining Batch",
        "reference_name": batch.name,
        "description": _("{0} variance of {1} {2} fine exceeds tolerance {3} (reconciliation {4})").format(
            batch.metal_type, reconciliation.variance_fine_weight, batch.weight_uom,
            reconciliation.tolerance, reconciliation.name),
        "resolution": _("Pending approver review"),
    }).insert(ignore_permissions=True)
