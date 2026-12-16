import frappe
from frappe import _
from frappe.model.document import Document

from metal_refinery_tz.metal_refinery_tz.services.bullion import validate_bar
from metal_refinery_tz.metal_refinery_tz.services.lot_status import refresh_finished_lots


class MetalBarRegister(Document):
    def validate(self):
        validate_bar(self)

    def after_insert(self):
        refresh_finished_lots(self.refining_batch, self.metal_type)

    def on_trash(self):
        if self.status != "In Vault":
            frappe.throw(_("A released bar cannot be deleted"))
        if frappe.db.exists("Metal Release Line", {"bar": self.name, "docstatus": ("<", 2)}):
            frappe.throw(_("Remove bar {0} from its release authorization first").format(self.bar_id))

    def after_delete(self):
        refresh_finished_lots(self.refining_batch, self.metal_type)
