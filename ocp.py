class StandardPrice:
    def calculate(self, fee):
        return fee


class PremiumPrice:
    def calculate(self, fee):
        return fee * 0.90


class VIPPrice:
    def calculate(self, fee):
        return fee * 0.80


class ReservationService:
    def reserve(self, student, fee, pricing):
        price = pricing.calculate(fee)
        print(f"{student}: {price:.2f} EUR")


service = ReservationService()

service.reserve("Student1", 100, PremiumPrice())
service.reserve("Student2", 100, StandardPrice())
service.reserve("Student3", 100, VIPPrice())