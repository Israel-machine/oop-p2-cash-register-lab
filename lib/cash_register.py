#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount = 0): #creates instance object
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []
    
    #METHODS
    def add_item(self, item, price, quantity):
        self.total += (price * quantity)
        self.items.append(item)

        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity
        }
        self.previous_transactions.append(transaction)
      
    def apply_discount(self):
        if not self.previous_transactions:
           print("There is no discount to apply")
           return
        if type(self.discount)is int and 0 <= self.discount <= 100:
          savings = self.total * (self.discount/100)
          self.total -= savings
          self.previous_transactions.pop()
          if self.items:
             self.items.pop()
        else:
          print("not valid discount")

            
    def void_last_transaction(self):
        if not self.previous_transactions:
           print("There is no transaction to void")
           return
        last_txn = self.previous_transactions.pop()

        if self.items:
           self.items.pop()

        cost_to_remove = last_txn["price"] * last_txn["quantity"]
        self.total -= cost_to_remove
        pass
        


    
        