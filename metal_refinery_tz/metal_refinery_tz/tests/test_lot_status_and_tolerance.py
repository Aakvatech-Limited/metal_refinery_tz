"""Lot status lifecycle and reconciliation tolerance rules."""
from decimal import Decimal
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

import frappe

from metal_refinery_tz.metal_refinery_tz.services import lot_status, reconciliation

LOT_STATUS = "metal_refinery_tz.metal_refinery_tz.services.lot_status"
RECONCILIATION = "metal_refinery_tz.metal_refinery_tz.services.reconciliation"


def lot(**kwargs):
    return SimpleNamespace(name="LOT-1", initial_weight=100, **kwargs)


class TestLotStatus(TestCase):
    def status(self, allocated, barred=False):
        with (
            patch(f"{LOT_STATUS}.is_barred", return_value=barred),
            patch(f"{LOT_STATUS}.submitted_allocation", return_value=Decimal(allocated)),
        ):
            return lot_status.lot_status(lot())

    def test_unallocated_lot_is_available(self):
        self.assertEqual(self.status(0), lot_status.AVAILABLE)

    def test_partly_allocated_lot(self):
        self.assertEqual(self.status(40), lot_status.PARTLY_CONSUMED)

    def test_fully_allocated_lot_is_consumed(self):
        self.assertEqual(self.status(100), lot_status.CONSUMED)

    def test_barred_wins_over_allocation(self):
        self.assertEqual(self.status(0, barred=True), lot_status.BARRED)

    def test_barred_lot_cannot_be_refined(self):
        with self.assertRaises(frappe.ValidationError):
            lot_status.block_barred_input(lot(status=lot_status.BARRED))


class TestReconciliationTolerance(TestCase):
    def apply(self, tolerance, limit):
        doc = SimpleNamespace(tolerance=tolerance)
        with patch(f"{RECONCILIATION}.settings_tolerance", return_value=Decimal(limit)):
            reconciliation.apply_tolerance(doc)
        return doc.tolerance

    def test_empty_tolerance_uses_settings(self):
        self.assertEqual(self.apply(0, "0.5"), 0.5)

    def test_tolerance_above_settings_is_rejected(self):
        with self.assertRaises(frappe.ValidationError):
            self.apply(5, "0.5")

    def test_over_tolerance_detection(self):
        doc = SimpleNamespace(variance_fine_weight=-0.6, tolerance=0.5)
        self.assertTrue(reconciliation.is_over_tolerance(doc))
