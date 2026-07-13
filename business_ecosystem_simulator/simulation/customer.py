"""Customer simulation model for the virtual market."""

from dataclasses import dataclass


@dataclass
class CustomerProfile:
    """Represents a customer in the market simulation."""

    id: int
    budget: float = 1000.0
    loyalty: float = 50.0
    preferred_industry: str = "general"
    purchase_frequency: int = 2
    satisfaction: float = 65.0

    def monthly_spend_target(self) -> float:
        """Return the customers planned spend for one month."""
        frequency_factor = max(0.5, min(self.purchase_frequency / 4.0, 1.5))
        loyalty_factor = 0.8 + (self.loyalty / 125.0)
        return max(0.0, self.budget * 0.18 * frequency_factor * loyalty_factor)

    def update_satisfaction(self, purchase_success_ratio: float, price_sensitivity: float) -> None:
        """Adjust satisfaction based on purchase success and price experience."""
        change = (purchase_success_ratio - 0.6) * 25.0
        change -= max(0.0, price_sensitivity - 1.0) * 12.5
        self.satisfaction = max(0.0, min(100.0, self.satisfaction + change))
