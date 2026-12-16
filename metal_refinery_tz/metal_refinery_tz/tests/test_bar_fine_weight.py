"""Regression tests for batch fine-metal conservation during bar registration.

Run with: bench --site SITE run-tests --app metal_refinery_tz
"""
import unittest
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import frappe

from metal_refinery_tz.metal_refinery_tz.services.bullion import validate_bar

ROUNDS = "metal_refinery_tz.metal_refinery_tz.services.refining_rounds"


def _bar(fine_gross, name=None):
    return SimpleNamespace(
        name=name,
        refining_batch="RBAT-TEST-001",
        company="Test Company",
        metal_type="Gold",
        ownership="Company Owned",
        owner_customer=None,
        uom="Gram",
        weight=fine_gross,
        purity_percent=100,
        fine_weight=None,
        warehouse=None,
        status="In Vault",
        get_doc_before_save=lambda: None,
    )


def _batch(input_fine=100, finished_fine=100, finished_gross=1000):
    return SimpleNamespace(
        name="RBAT-TEST-001",
        docstatus=1,
        company="Test Company",
        metal_type="Gold",
        ownership="Company Owned",
        weight_uom="Gram",
        final_assay_confirmed=1,
        finished_fine=finished_fine,
        inputs=[SimpleNamespace(metal_type="Gold", fine_weight=input_fine)],
        outputs=[SimpleNamespace(output_type="Finished Metal", metal_type="Gold",
                                 output_lot="LOT-FIN", weight=finished_gross)],
    )


def _existing(name, fine_weight, weight=0):
    return SimpleNamespace(name=name, fine_weight=fine_weight, weight=weight)


def _only_reconciliation_exists(doctype, *args, **kwargs):
    return doctype == "Refining Batch Reconciliation"


class TestBarFineWeight(unittest.TestCase):
    def _validate(self, bar, batch, existing=None):
        with (
            patch("frappe.qb", new=MagicMock()),
            patch("frappe.get_doc", return_value=batch),
            patch("frappe.get_all", return_value=existing or []),
            patch("frappe.db.exists", side_effect=_only_reconciliation_exists),
            patch(f"{ROUNDS}.require_final_outputs",
                  return_value={"Gold": Decimal(str(batch.finished_fine))}),
        ):
            validate_bar(bar)

    def test_exact_available_quantity_is_allowed(self):
        bar = _bar(40)
        self._validate(bar, _batch(100, 95), [_existing("OLD", 55)])
        self.assertEqual(bar.fine_weight, 40)

    def test_multiple_bars_cannot_exceed_finished_output(self):
        with self.assertRaises(frappe.ValidationError):
            self._validate(
                _bar(46), _batch(100, 95), [_existing("OLD", 50)]
            )

    def test_incorrect_finished_output_cannot_exceed_input_purity(self):
        with self.assertRaises(frappe.ValidationError):
            self._validate(_bar(101), _batch(100, 110))

    def test_no_finished_metal_cannot_be_registered(self):
        with self.assertRaises(frappe.ValidationError):
            self._validate(_bar(1), _batch(100, 0))

    def test_existing_record_is_excluded_when_revalidating(self):
        bar = _bar(40, name="SAME")
        self._validate(
            bar, _batch(100, 100),
            [_existing("SAME", 40), _existing("OTHER", 60)],
        )

    def test_no_one_microgram_overage_is_permitted(self):
        with self.assertRaises(frappe.ValidationError):
            self._validate(_bar(0.000002), _batch(1, 1), [
                _existing("OLD", 0.999999)
            ])

    def test_bar_gross_weight_cannot_exceed_finished_output(self):
        with self.assertRaises(frappe.ValidationError):
            self._validate(_bar(30), _batch(100, 100, finished_gross=50), [_existing("OLD", 25, weight=25)])

    def test_unconfirmed_final_assay_blocks_bars(self):
        batch = _batch()
        batch.final_assay_confirmed = 0
        with self.assertRaises(frappe.ValidationError):
            self._validate(_bar(1), batch)
