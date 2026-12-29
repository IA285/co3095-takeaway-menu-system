import json
import os
import shutil
from src.data.exceptions import (
    DuplicateOrderError,
    OrderNotFoundError,
    InvalidOrderStateError,
)

REQUIRED_ORDER_KEYS = {
    "order_id",
    "customer_id",
    "timestamp",
    "items",
    "gross_total",
    "status",
}

VALID_STATUSES = {
    "PLACED",
    "PREPARING",
    "READY",
    "OUT_FOR_DELIVERY",
    "COMPLETED",
    "CANCELLED",
}


def LoadOrdersALL(filepath: str) -> dict:
    #loads all of orders from text file safely
    if not os.path.exists(filepath):
        return {}

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            content = file.read().strip()
            if not content:
                return {}
            data = json.loads(content)
            if not isinstance(data, dict):
                raise ValueError("Root structure must be a JSON object.")
            return data
    except (json.JSONDecodeError, ValueError):
        # Keeps copy
        PathBackup = f"{filepath}.bak"
        shutil.copy2(filepath, PathBackup)
        return {}


def WriteOrdersALL(orders: dict, filepath: str) -> None:
    #writes all of orders to text file safely
    parent_dir = os.path.dirname(filepath)
    if parent_dir and not os.path.exists(parent_dir):
        os.makedirs(parent_dir, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(orders, file, indent=2)


def ValidateOrdersSchema(order_record: dict) -> None:
    #validates order dictionary has required things
    if not isinstance(order_record, dict):
        raise ValueError("Order record must be a dictionary.")

    missing_keys = REQUIRED_ORDER_KEYS - set(order_record.keys())
    if missing_keys:
        raise ValueError(f"Missing required order keys: {sorted(missing_keys)}")

    if not isinstance(order_record["order_id"], str) or not order_record["order_id"].strip():
        raise ValueError("order_id must be a non-empty string.")

    if not isinstance(order_record["items"], list) or len(order_record["items"]) == 0:
        raise ValueError("items must be a non-empty list.")

    if not isinstance(order_record["gross_total"], (int, float)) or order_record["gross_total"] < 0:
        raise ValueError("gross_total must be a non-negative number.")

    if order_record["status"] not in VALID_STATUSES:
        raise ValueError(f"Invalid order status: {order_record['status']}")


def SaveOrder(order_record: dict, filepath: str = "orders.txt") -> bool:
    #validates order schema
    #also checks for any duplicate IDs
    #saves to a text file
    ValidateOrdersSchema(order_record)
    orders = LoadOrdersALL(filepath)
    order_id = order_record["order_id"]

    if order_id in orders:
        raise DuplicateOrderError(f"Order with ID '{order_id}' already exists.")

    orders[order_id] = order_record
    WriteOrdersALL(orders, filepath)
    return True


def LoadOrderByID(order_id: str, filepath: str = "orders.txt") -> dict:
    #reads text file and returns matching order
    if not isinstance(order_id, str) or not order_id.strip():
        raise ValueError("order_id must be a non-empty string.")

    orders = LoadOrdersALL(filepath)
    if order_id not in orders:
        raise OrderNotFoundError(f"Order with ID '{order_id}' not found.")

    return orders[order_id]


def UpdateStatusOfOrder(order_id: str, new_status: str, filepath: str = "orders.txt") -> dict:
    #updates order status unless if cancelled
    """Updates an order's status in the text file unless the order is already cancelled."""
    if new_status not in VALID_STATUSES:
        raise InvalidOrderStateError(f"Invalid status '{new_status}'.")

    orders = LoadOrdersALL(filepath)
    if order_id not in orders:
        raise OrderNotFoundError(f"Order with ID '{order_id}' not found.")

    order = orders[order_id]
    if order["status"] == "CANCELLED":
        raise InvalidOrderStateError(
            f"Cannot modify cancelled order '{order_id}'."
        )

    order["status"] = new_status
    orders[order_id] = order
    WriteOrdersALL(orders, filepath)
    return order