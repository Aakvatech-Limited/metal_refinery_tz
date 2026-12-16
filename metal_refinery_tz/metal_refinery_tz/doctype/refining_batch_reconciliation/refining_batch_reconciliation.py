import frappe
from frappe.model.document import Document

from metal_refinery_tz.metal_refinery_tz.services.reconciliation import validate_reconciliation
from metal_refinery_tz.metal_refinery_tz.services.refining import provisional_unaccounted


class RefiningBatchReconciliation(Document):
    def validate(self):
        validate_reconciliation(self)

    def on_submit(self):
        batch = frappe.get_doc("Refining Batch", self.refining_batch)
        has_finished = any(row.output_type == "Finished Metal" for row in batch.outputs)
        self.update_batch({
            "final_assay_confirmed": 1 if has_finished else 0,
            "status": "Closed",
            # The measured variance replaces the provisional figure on the batch.
            "unaccounted_fine_weight": self.variance_fine_weight,
        })

    def on_cancel(self):
        batch = frappe.db.get_value(
            "Refining Batch", self.refining_batch,
            ["input_fine_weight", "output_fine_weight"], as_dict=True,
        )
        self.update_batch({
            "final_assay_confirmed": 0,
            "status": "Awaiting Reconciliation",
            "unaccounted_fine_weight": provisional_unaccounted(batch),
        })

    def update_batch(self, values):
        frappe.db.set_value("Refining Batch", self.refining_batch, values, update_modified=False)
