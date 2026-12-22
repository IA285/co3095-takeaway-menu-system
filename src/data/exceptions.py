class DuplicateOrderError(Exception):
    #Raised for when order with same ID exists
    pass

class OrderNotFoundError(Exception):
    #Raised for when order ID cannot be found in storage
    pass

class InvalidOrderStateError(Exception):
    #Raised when attempting to change an order that is cancelled or invalid status
    pass