from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class UPI(Payment):
    def pay(self,amount):
        print(f"Paid ₹{amount} using UPI")

class Card(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Card")

upi = UPI()
card = Card()

upi.pay(5000)
card.pay(2000)
