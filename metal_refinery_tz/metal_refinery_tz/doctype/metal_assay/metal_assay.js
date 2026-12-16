const ASSAY_SERVICE = "metal_refinery_tz.metal_refinery_tz.services.assay";

frappe.ui.form.on("Metal Assay", {
    refresh(frm) {
        load_samples(frm);
    },

    metal_intake(frm) {
        // An assay tests either an intake or a refinery output lot, never both.
        if (frm.doc.metal_intake && frm.doc.metal_lot) frm.set_value("metal_lot", null);
        frm.set_value("sample_id", null);
        load_samples(frm);
    },

    metal_lot(frm) {
        if (frm.doc.metal_lot && frm.doc.metal_intake) frm.set_value("metal_intake", null);
        frm.set_value("sample_id", null);
        load_samples(frm);
    },

    sample_id(frm) {
        const sample = (frm.known_samples || []).find(row => row.sample_id === frm.doc.sample_id);
        if (!sample) return;
        frm.set_value("sample_weight", sample.sample_weight);
        frm.set_value("uom", sample.uom);
    },
});

function load_samples(frm) {
    frm.known_samples = [];
    set_sample_options(frm, []);
    if (frm.doc.metal_intake) {
        frappe.call({
            method: `${ASSAY_SERVICE}.get_intake_samples`,
            args: { intake: frm.doc.metal_intake },
            callback({ message }) {
                frm.known_samples = message || [];
                set_sample_options(frm, frm.known_samples.map(row => row.sample_id));
            },
        });
    } else if (frm.doc.metal_lot) {
        frappe.call({
            method: `${ASSAY_SERVICE}.get_lot_samples`,
            args: { lot: frm.doc.metal_lot },
            callback({ message }) {
                frm.known_samples = message.samples;
                set_sample_options(frm, [message.next_sample_id, ...message.samples.map(row => row.sample_id)]);
                if (frm.doc.docstatus !== 0) return;
                if (!frm.doc.sample_id) frm.set_value("sample_id", message.next_sample_id);
                if (!frm.doc.uom) frm.set_value("uom", message.uom);
            },
        });
    }
}

function set_sample_options(frm, sample_ids) {
    // Autocomplete reads df.options only when first drawn, so hand the list to the control too.
    frm.fields_dict.sample_id.df.options = sample_ids;
    frm.fields_dict.sample_id.set_data(sample_ids);
}
