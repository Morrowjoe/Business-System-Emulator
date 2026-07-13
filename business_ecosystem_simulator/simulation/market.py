"""Market domain model for the simulation engine."""

from dataclasses import dataclass


@dataclass
class Market:
    """Represents the current market conditions."""

    demand_index: float = 0.0
    supply_index: float = 0.0
    competition_index: float = 0.0
    average_price: float = 0.0
    purchase_volume: int = 0
    total_revenue: float = 0.0
    average_satisfaction: float = 0.0
    inventory_consumed: int = 0

    def update(
        self,
        demand_index: float,
        supply_index: float,
        competition_index: float,
        average_price: float,
        purchase_volume: int = 0,
        total_revenue: float = 0.0,
        average_satisfaction: float = 0.0,
        inventory_consumed: int = 0,
    ) -> None:
        """Update the market snapshot."""
        self.demand_index = demand_index
        self.supply_index = supply_index
        self.competition_index = competition_index
        self.average_price = average_price
        self.purchase_volume = purchase_volume
        self.total_revenue = total_revenue
        self.average_satisfaction = average_satisfaction
        self.inventory_consumed = inventory_consumed
