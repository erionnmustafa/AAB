
from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CashPayment(Payment):
    def pay(self, amount):
        print(f"Pagesa me para: {amount} EUR")


class CardPayment(Payment):
    def pay(self, amount):
        print(f"Pagesa me kartele: {amount} EUR")


class ReservationService:
    def __init__(self, payment: Payment):
        self.payment = payment

    def reserve(self, amount):
        self.payment.pay(amount)
        print("Rezervimi u realizua.")


service1 = ReservationService(CashPayment())
service1.reserve(100)

service2 = ReservationService(CardPayment())
service2.reserve(90)
