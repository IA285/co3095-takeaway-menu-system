import os
import tempfile
import unittest
from src.data.order_storage import (SaveOrder, LoadOrderByID)


class OrderStorageTESTbva(unittest.TestCase):
    def setUp(self):
        self.DirTemp = tempfile.TemporaryDirectory()
        self.filepath = os.path.join(self.DirTemp.name, "orders.txt")
        self.valid_order = {
            "order_id": "ORDER-10",
            "customer_id": "CUSTOMER-20",
            "timestamp": "2026-12-22T16:15:00",
            "items": ["Pizza"],
            "gross_total": 0.0,
            "status": "PLACED",
        }

    def tearDown(self):
        self.DirTemp.cleanup()

    #zero total allowed
    def test_zero_total(self):
        self.assertTrue(SaveOrder(self.valid_order, self.filepath))
        self.assertEqual(LoadOrderByID("ORDER-10", self.filepath)["gross_total"], 0.0)

    #negative total rejected
    def test_negative_total(self):
        self.valid_order["gross_total"] = -0.01
        with self.assertRaises(ValueError):
            SaveOrder(self.valid_order, self.filepath)

    #empty items list rejected
    def test_empty_items(self):
        self.valid_order["items"] = []
        with self.assertRaises(ValueError):
            SaveOrder(self.valid_order, self.filepath)

    #blank order id rejected
    def test_blank_order_id(self):
        self.valid_order["order_id"] = "   "
        with self.assertRaises(ValueError):
            SaveOrder(self.valid_order, self.filepath)


if __name__ == "__main__":
    unittest.main()