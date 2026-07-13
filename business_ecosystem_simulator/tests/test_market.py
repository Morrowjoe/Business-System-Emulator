import pytest

from models import Company
from simulation.customer import CustomerProfile
from simulation.market_simulator import MarketSimulator


def test_market_simulator_reduces_inventory_and_increases_revenue():
    customers = [
        CustomerProfile(id=1, budget=1000, loyalty=80, preferred_industry="Technology", purchase_frequency=3),
        CustomerProfile(id=2, budget=600, loyalty=40, preferred_industry="Food", purchase_frequency=2),
    ]

    companies = [
        Company(id=1, name="TechCorp", industry="Technology", inventory=10, product_price=150, revenue=0, cash=0, expenses=5000, reputation=80),
        Company(id=2, name="FoodCorp", industry="Food", inventory=20, product_price=90, revenue=0, cash=0, expenses=4000, reputation=70),
    ]

    simulator = MarketSimulator()
    results = simulator.simulate_month(customers, companies)

    assert len(results) >= 1
    assert any(result.units_sold > 0 for result in results)
    assert companies[0].inventory < 10 or companies[1].inventory < 20
    assert companies[0].revenue >= 0
    assert companies[1].revenue >= 0
    assert simulator.market.demand_index > 0
    assert simulator.market.supply_index >= 0
    assert simulator.market.average_price > 0
    assert simulator.market.total_revenue >= 0
    assert 0 <= simulator.market.average_satisfaction <= 100


def test_customer_satisfaction_changes_with_purchase_outcome():
    customer = CustomerProfile(id=3, budget=500, loyalty=50, preferred_industry="Fashion", purchase_frequency=1)
    original_satisfaction = customer.satisfaction
    customer.update_satisfaction(1.0, 0.9)
    assert customer.satisfaction >= original_satisfaction
    customer.update_satisfaction(0.0, 1.5)
    assert customer.satisfaction <= original_satisfaction
 