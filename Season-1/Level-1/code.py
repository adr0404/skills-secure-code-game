'''
Welcome to Secure Code Game Season-1/Level-1!

Follow the instructions below to get started:

1. tests.py is passing but code.py is vulnerable
2. Review the code. Can you spot the bug?
3. Fix the code but ensure that tests.py passes
4. Run hack.py and if passing then CONGRATS!
5. If stuck then read the hint
6. Compare your solution with solution.py
'''

from collections import namedtuple
from decimal import Decimal

Order = namedtuple('Order', 'id, items')
Item = namedtuple('Item', 'type, description, amount, quantity')

MAX_QUANTITY = 100          # maximum quantity of a single product
MAX_TOTAL = Decimal(1000000) # maximum value of products in one order

def validorder(order: Order):
    # Decimal instead of float: floats lose small amounts next to huge ones
    # and cannot represent values such as 1.1 exactly
    payments = Decimal('0')
    expenses = Decimal('0')

    for item in order.items:
        amount = Decimal(str(item.amount))
        if not amount.is_finite():
            return "Invalid item amount: %s" % item.amount

        if item.type == 'payment':
            payments += amount
        elif item.type == 'product':
            if type(item.quantity) is not int or not 0 < item.quantity <= MAX_QUANTITY:
                return "Invalid item quantity: %s" % item.quantity
            if amount < 0:
                return "Invalid item amount: %s" % item.amount
            expenses += amount * item.quantity
        else:
            return "Invalid item type: %s" % item.type

    if expenses > MAX_TOTAL:
        return "Total amount payable for an order exceeded"

    net = payments - expenses
    if net != 0:
        return "Order ID: %s - Payment imbalance: $%0.2f" % (order.id, net)
    return "Order ID: %s - Full payment received!" % order.id
