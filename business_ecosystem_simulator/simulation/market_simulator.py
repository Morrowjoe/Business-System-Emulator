"""Market simulation engine for customer demand, supply, and company revenue."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, Iterable, List

from models import Company
from simulation.customer import CustomerProfile
from simulation.market import Market


@dataclass
class PurchaseResult:
    company_id: int
    company_name: str
    industry: str
    units_sold: int
    revenue: float
    inventory_consumed: int
    customer_satisfaction: float


@dataclass
class MarketSimulator:
    """Simulates virtual market interactions between customers and companies."""

    market: Market = field(default_factory=Market)
    demand: float = 0.0
    supply: float = 0.0
    revenue_by_company: Dict[int, float] = field(default_factory=dict)
    satisfaction_by_company: Dict[int, float] = field(default_factory=dict)

    def simulate_month(self, customers: Iterable[CustomerProfile], companies: Iterable[Company]) -> List[PurchaseResult]:
        """Run a full market simulation for one month."""
        company_map = {company.id: company for company in companies}
        industry_companies = defaultdict(list)
        for company in companies:
            industry_companies[company.industry.lower()].append(company)

        total_demand = 0.0
        total_supply = 0.0
        results: List[PurchaseResult] = []

        total_revenue = 0.0
        total_satisfaction = 0.0
        customer_count = 0

        for customer in customers:
            industry_key = customer.preferred_industry.lower()
            candidates = industry_companies.get(industry_key) or list(companies)
            purchase_target = customer.monthly_spend_target()
            total_demand += purchase_target

            available_companies = [c for c in candidates if c.inventory > 0]
            if not available_companies:
                customer.update_satisfaction(0.0, 1.2)
                total_satisfaction += customer.satisfaction
                customer_count += 1
                continue

            scored_companies = self._score_companies_for_customer(customer, available_companies)
            budget_remaining = min(customer.budget, purchase_target)
            units_purchased = 0
            revenue_gained = 0.0

            for company, score in scored_companies:
                if budget_remaining <= 0.0 or company.inventory <= 0:
                    break

                unit_price = float(company.product_price)
                price_adjustment = 1.0 + (1.0 - min(1.0, customer.satisfaction / 100.0)) * 0.15
                effective_price = unit_price * price_adjustment
                affordable_units = int(budget_remaining // effective_price)
                if affordable_units <= 0:
                    continue

                demand_units = max(1, int((score / 100.0) * customer.purchase_frequency))
                sold_units = min(affordable_units, demand_units, company.inventory)
                sale_amount = sold_units * effective_price

                company.inventory -= sold_units
                company.revenue += int(round(sale_amount))
                company.cash += int(round(sale_amount))
                budget_remaining -= sale_amount
                units_purchased += sold_units
                revenue_gained += sale_amount

                self.revenue_by_company[company.id] = self.revenue_by_company.get(company.id, 0.0) + sale_amount
                self.satisfaction_by_company[company.id] = (self.satisfaction_by_company.get(company.id, 0.0) + customer.satisfaction) / 2.0
                total_supply += sold_units
                total_revenue += sale_amount

                results.append(
                    PurchaseResult(
                        company_id=company.id,
                        company_name=company.name,
                        industry=company.industry,
                        units_sold=sold_units,
                        revenue=sale_amount,
                        inventory_consumed=sold_units,
                        customer_satisfaction=customer.satisfaction,
                    )
                )

            purchase_success_ratio = min(1.0, units_purchased / max(1, customer.purchase_frequency))
            price_sensitivity = 1.0 + abs(budget_remaining - purchase_target) / max(1.0, purchase_target)
            customer.update_satisfaction(purchase_success_ratio, price_sensitivity)
            total_satisfaction += customer.satisfaction
            customer_count += 1

        self.demand = total_demand
        self.supply = total_supply
        average_satisfaction = total_satisfaction / customer_count if customer_count else 0.0
        self.market.update(
            demand_index=min(1.0, total_demand / max(1.0, len(customers) * 300.0)),
            supply_index=min(1.0, total_supply / max(1.0, len(customers) * 3.0)),
            competition_index=min(1.0, len(company_map) / max(1.0, len(customers) / 3.0)),
            average_price=self._calculate_average_price(company_map.values()),
            purchase_volume=int(total_supply),
            total_revenue=total_revenue,
            average_satisfaction=average_satisfaction,
            inventory_consumed=int(total_supply),
        )

        for company in companies:
            company.profit = company.revenue - company.expenses

        return results

    def _score_companies_for_customer(self, customer: CustomerProfile, companies: List[Company]):
        """Score companies by loyalty, reputation, and price attractiveness."""
        scored = []
        for company in companies:
            industry_match = 1.0 if company.industry.lower() == customer.preferred_industry.lower() else 0.75
            reputation_factor = max(0.5, min(company.reputation / 100.0, 1.0))
            price_factor = max(0.1, 1.0 - (company.product_price - 100) / 400.0)
            loyalty_factor = 1.0 + (customer.loyalty - 50.0) / 200.0
            score = 100.0 * industry_match * reputation_factor * price_factor * loyalty_factor
            scored.append((company, score))
        scored.sort(key=lambda pair: pair[1], reverse=True)
        return scored

    def _calculate_average_price(self, companies: Iterable[Company]) -> float:
        prices = [float(company.product_price) for company in companies if company.product_price > 0]
        return sum(prices) / len(prices) if prices else 0.0
