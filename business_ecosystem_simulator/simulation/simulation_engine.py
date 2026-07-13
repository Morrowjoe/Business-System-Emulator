"""Simulation engine for advancing the ecosystem month by month."""

from dataclasses import dataclass
from typing import Iterable, Optional

from models import Company
from simulation.customer import CustomerProfile
from simulation.economy import Economy
from simulation.market import Market
from simulation.market_simulator import MarketSimulator


@dataclass
class SimulationState:
    """Serializable state describing the current simulation snapshot."""

    month: int = 1
    year: int = 2026
    is_running: bool = True
    economy: Economy = None
    market: Market = None

    def __post_init__(self):
        if self.economy is None:
            self.economy = Economy()
        if self.market is None:
            self.market = Market()


class SimulationEngine:
    """Controls month-by-month simulation progression."""

    def __init__(self, initial_state: Optional[SimulationState] = None, market_simulator: Optional[MarketSimulator] = None):
        self.state = initial_state or SimulationState()
        self.market_simulator = market_simulator or MarketSimulator(self.state.market)

    def advance_one_month(self, customers: Optional[Iterable[CustomerProfile]] = None, companies: Optional[Iterable[Company]] = None) -> SimulationState:
        """Advance the simulation by one month and update the underlying state."""
        if not self.state.is_running:
            return self.state

        if self.state.month == 12:
            self.state.month = 1
            self.state.year += 1
        else:
            self.state.month += 1

        self._update_metrics()
        if customers is not None and companies is not None:
            self.simulate_market(customers, companies)
        return self.state

    def simulate_market(self, customers: Iterable[CustomerProfile], companies: Iterable[Company]):
        """Simulate market activity using customer demand and company supply."""
        self.market_simulator.market = self.state.market
        return self.market_simulator.simulate_month(customers, companies)

    def pause(self) -> None:
        """Pause the simulation."""
        self.state.is_running = False

    def resume(self) -> None:
        """Resume the simulation."""
        self.state.is_running = True

    def reset(self) -> SimulationState:
        """Reset the simulation to its initial state."""
        self.state = SimulationState()
        return self.state

    def get_state(self) -> SimulationState:
        """Return the current simulation state."""
        return self.state

    def _update_metrics(self) -> None:
        """Apply a simple deterministic update to economy and market metrics."""
        growth = 0.02 + (self.state.month % 6) * 0.01
        inflation = 0.01 + (self.state.month % 4) * 0.005
        unemployment = 0.04 + (self.state.month % 3) * 0.01
        confidence = 0.7 + (self.state.month % 5) * 0.03

        demand = 0.6 + (self.state.month % 7) * 0.04
        supply = 0.55 + (self.state.month % 5) * 0.03
        competition = 0.4 + (self.state.month % 4) * 0.05
        price = 100 + self.state.month * 2

        self.state.economy.update(growth, inflation, unemployment, confidence)
        self.state.market.update(demand, supply, competition, price)

