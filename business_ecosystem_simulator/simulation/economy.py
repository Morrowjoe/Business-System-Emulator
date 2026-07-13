"""Economy domain model for the simulation engine."""

from dataclasses import dataclass


@dataclass
class Economy:
    """Represents the current economic state."""

    inflation_rate: float = 0.0
    unemployment_rate: float = 0.0
    growth_rate: float = 0.0
    consumer_confidence: float = 0.0

    def update(self, growth_rate: float, inflation_rate: float, unemployment_rate: float, consumer_confidence: float) -> None:
        """Update the economy snapshot."""
        self.growth_rate = growth_rate
        self.inflation_rate = inflation_rate
        self.unemployment_rate = unemployment_rate
        self.consumer_confidence = consumer_confidence

