frappe.ui.form.on("Metal Purchase Settlement", {
	setup(frm) {
		// List only prices that can settle this document; the user still picks the deal's price.
		frm.set_query("price_fixing", () => {
			const filters = { docstatus: 1 };
			for (const field of ["company", "metal_type", "currency"]) {
				if (frm.doc[field]) filters[field] = frm.doc[field];
			}
			return { filters };
		});
	},
});
