import os
import tempfile
import unittest
from src.data.order_storage import (SaveOrder, LoadOrderByID, UpdateStatusOfOrder)
from src.data.exceptions import (DuplicateOrderError, OrderNotFoundError, InvalidOrderStateError)


class OrderStorageTESTep(unittest.TestCase):
    def setUp(self):
        self.DirTemp = tempfile.TemporaryDirectory()
        self.filepath = os.path.join(self.DirTemp.name, "orders.txt")
        self.valid_order = {
            "order_id": "ORDER-01",
            "customer_id": "CUSTOMER-10",
            "timestamp": "2026-12-22T16:07:00",
            "items": ["Burger", "Wedges"],
            "gross_total": 12.50,
            "status": "PLACED",
        }

    def tearDown(self):
        self.DirTemp.cleanup()

    #valid order (save and retrieve)
    def test_save_plus_load_order(self):
        result = SaveOrder(self.valid_order, self.filepath)
        self.assertTrue(result)
        loaded = LoadOrderByID("ORDER-01", self.filepath)
        self.assertEqual(loaded["customer_id"], "CUSTOMER-10")
        self.assertEqual(loaded["status"], "PLACED")

    #invalid schema (value error)
    def test_save_invalid_schema(self):
        incorrect = {"order_id": "ORDER-02", "status": "PLACED"}
        with self.assertRaises(ValueError):
            SaveOrder(incorrect, self.filepath)

    #duplicated id (order)
    def test_duplicate_order_id(self):
        SaveOrder(self.valid_order, self.filepath)
        with self.assertRaises(DuplicateOrderError):
            SaveOrder(self.valid_order, self.filepath)

    #missing id
    def test_missing_id(self):
        with self.assertRaises(OrderNotFoundError):
            LoadOrderByID("ORDER-99", self.filepath)

    #cancelled order cannot be touched
    def test_no_change_cancelled(self):
        self.valid_order["status"] = "CANCELLED"
        SaveOrder(self.valid_order, self.filepath)
        with self.assertRaises(InvalidOrderStateError):
            UpdateStatusOfOrder("ORDER-01", "COMPLETED", self.filepath)

    #valid status update
    def test_update_valid_order(self):
        SaveOrder(self.valid_order, self.filepath)
        updated = UpdateStatusOfOrder("ORDER-01", "COMPLETED", self.filepath)
        self.assertEqual(updated["status"], "COMPLETED")


if __name__ == "__main__":
    unittest.main()