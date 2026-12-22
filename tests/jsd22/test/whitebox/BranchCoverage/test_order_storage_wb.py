import os
import tempfile
import unittest
from src.data.order_storage import (LoadOrdersALL, LoadOrderByID, UpdateStatusOfOrder, ValidateOrdersSchema)
from src.data.exceptions import (InvalidOrderStateError, OrderNotFoundError)


class OrderStorageTESTwb(unittest.TestCase):
    def setUp(self):
        self.DirTemp = tempfile.TemporaryDirectory()
        self.filepath = os.path.join(self.DirTemp.name, "orders.txt")

    def tearDown(self):
        self.DirTemp.cleanup()

    #corrupted file makes backup and returns empty
    def test_corrupted_file_backup(self):
        with open(self.filepath, "w", encoding="utf-8") as f:
            f.write("{bad json")
        result = LoadOrdersALL(self.filepath)
        self.assertEqual(result, {})
        self.assertTrue(os.path.exists(f"{self.filepath}.bak"))

    #empty file returns empty dict
    def test_empty_file(self):
        with open(self.filepath, "w", encoding="utf-8") as f:
            f.write("   ")
        self.assertEqual(LoadOrdersALL(self.filepath), {})

    #non-dict json root makes backup
    def test_non_dict_json(self):
        with open(self.filepath, "w", encoding="utf-8") as f:
            f.write('["not", "a", "dict"]')
        self.assertEqual(LoadOrdersALL(self.filepath), {})
        self.assertTrue(os.path.exists(f"{self.filepath}.bak"))

    #wrong schema types and invalid status
    def test_invalid_schema_branches(self):
        with self.assertRaises(ValueError):
            ValidateOrdersSchema("not a dict")
        with self.assertRaises(ValueError):
            ValidateOrdersSchema({
                "order_id": "ORDER-30",
                "customer_id": "CUSTOMER-30",
                "timestamp": "2026-12-22T16:20:00",
                "items": ["Wrap"],
                "gross_total": 8.0,
                "status": "UNKNOWN_STATUS",
            })

    #blank id, invalid status and missing id errors
    def test_load_and_update_errors(self):
        with self.assertRaises(ValueError):
            LoadOrderByID("   ", self.filepath)
        with self.assertRaises(InvalidOrderStateError):
            UpdateStatusOfOrder("ORDER-01", "FAKE_STATUS", self.filepath)
        with self.assertRaises(OrderNotFoundError):
            UpdateStatusOfOrder("ORDER-MISSING", "COMPLETED", self.filepath)


if __name__ == "__main__":
    unittest.main()