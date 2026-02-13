from abc import ABC, abstractmethod

class PricingStrategy(ABC):
    @abstractmethod
    def calculate_fee(self, hours, rate):
        pass


class NormalPricing(PricingStrategy):
    def calculate_fee(self, hours, rate):
        return hours * rate


class PeakPricing(PricingStrategy):
    def calculate_fee(self, hours, rate):
        return hours * rate * 5


class WeekendPricing(PricingStrategy):
    def calculate_fee(self, hours, rate):
        return hours * rate
