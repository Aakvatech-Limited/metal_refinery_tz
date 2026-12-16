"""Refining batch reconciliation: measured recovery against assayed input, per metal."""
from collections import defaultdict
from decimal import Decimal

import frappe
from frappe import _

from metal_refinery_tz.metal_refinery_tz.services.metal_math import (
    decimal, fine, nonnegative, only_active, same_company, submitted, weight,
)
from metal_refinery_tz.metal_refinery_tz.services.refining_rounds import require_final_outputs

FINISHED = "Finished Metal"
PROCESS_LOSS = "Process Loss"


def validate_reconciliation(doc):
    batch = frappe.get_doc("Refining Batch", doc.refining_batch)
    submitted("Refining Batch", batch.name)
    same_company(doc, "Refining Batch", batch.name)
    only_active(doc, "refining_batch")
    if batch.metal_type != doc.metal_type:
        frappe.throw(_("Reconciliation metal differs from batch metal"))
    apply_tolerance(doc)
    balance = MetalBalance(batch)
    doc.set("metal_balance", balance.rows())
    primary = balance.row(batch.metal_type)
    doc.input_fine_weight = primary["input_fine_weight"]
    doc.accounted_fine_weight = primary["recovered_fine_weight"]
    doc.variance_fine_weight = primary["variance_fine_weight"]
    # Drafts may show an over-tolerance variance; submission needs the approval.
    if doc.docstatus == 1 and is_over_tolerance(doc):
        require_approved_exception(doc, batch)


def apply_tolerance(doc):
    limit = settings_tolerance()
    if not doc.tolerance:
        doc.tolerance = float(limit)
    nonnegative(doc.tolerance, _("Tolerance"))
    if limit > 0 and decimal(doc.tolerance) > limit:
        frappe.throw(_("Tolerance {0} exceeds the Default Loss Tolerance {1} in Metal Refinery Settings")
                     .format(doc.tolerance, limit))


def is_over_tolerance(doc):
    return abs(decimal(doc.variance_fine_weight)) > decimal(doc.tolerance)


def require_approved_exception(doc, batch):
    if not doc.variance_reason or not doc.approved_exception:
        frappe.throw(_("Variance above tolerance requires a reason and approved exception"))
    exception = frappe.get_doc("Metal Exception", doc.approved_exception)
    submitted("Metal Exception", exception.name)
    if (exception.company != doc.company
            or exception.reference_doctype != "Refining Batch"
            or exception.reference_name != batch.name):
        frappe.throw(_("Approved exception must reference this refining batch"))


def settings_tolerance():
    return decimal(frappe.db.get_single_value("Metal Refinery Settings", "default_loss_tolerance"))


class MetalBalance:
    """Input, recovered and declared-loss fine weight for every metal in a batch."""

    def __init__(self, batch):
        self.batch = batch
        self.inputs = defaultdict(Decimal)
        self.recovered = defaultdict(Decimal)
        self.declared_loss = defaultdict(Decimal)
        self._add_inputs()
        self._add_outputs()

    def rows(self):
        metals = [self.batch.metal_type] + sorted(
            {*self.inputs, *self.recovered, *self.declared_loss} - {self.batch.metal_type}
        )
        return [self.row(metal) for metal in metals]

    def row(self, metal):
        variance = self.inputs[metal] - self.recovered[metal]
        return {
            "metal_type": metal,
            "input_fine_weight": float(weight(self.inputs[metal])),
            "recovered_fine_weight": float(weight(self.recovered[metal])),
            "declared_loss_fine_weight": float(weight(self.declared_loss[metal])),
            "variance_fine_weight": float(weight(variance)),
        }

    def _add_inputs(self):
        results = self._assay_results()
        for row in self.batch.inputs:
            self.inputs[row.metal_type] += decimal(row.fine_weight)
            for result in results.get(row.input_assay, []):
                if result.metal_type != row.metal_type:
                    self.inputs[result.metal_type] += fine(row.input_weight, result.purity_percent)

    def _assay_results(self):
        """Fetch every input assay's results in one query."""
        assays = {row.input_assay for row in self.batch.inputs if row.input_assay}
        if not assays:
            return {}
        grouped = defaultdict(list)
        for result in frappe.get_all(
            "Metal Assay Result", filters={"parent": ("in", list(assays)), "parenttype": "Metal Assay"},
            fields=["parent", "metal_type", "purity_percent"],
        ):
            grouped[result.parent].append(result)
        return grouped

    def _add_outputs(self):
        has_finished = any(row.output_type == FINISHED for row in self.batch.outputs)
        # Finished metal counts at its final measured assay, not the provisional purity.
        measured = require_final_outputs(self.batch) if has_finished else {}
        for metal, quantity in measured.items():
            self.recovered[metal] += quantity
        for row in self.batch.outputs:
            if row.output_type == PROCESS_LOSS:
                self.declared_loss[row.metal_type] += decimal(row.fine_weight)
            elif row.output_type != FINISHED:
                self.recovered[row.metal_type] += decimal(row.fine_weight)
