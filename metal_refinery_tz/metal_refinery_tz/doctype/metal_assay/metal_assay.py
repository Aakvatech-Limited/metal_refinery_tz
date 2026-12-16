from frappe.model.document import Document

from metal_refinery_tz.metal_refinery_tz.services.assay import validate_assay
from metal_refinery_tz.metal_refinery_tz.services.automation import on_output_assay_submit


class MetalAssay(Document):
    def validate(self):
        validate_assay(self)

    def on_submit(self):
        on_output_assay_submit(self)
