#!/usr/bin/env python3
"""
Simple Vending Machine Business Simulation
Supervised by Grokbot

Tracks one or more machines, daily sales, inventory, and profit.
"""

import random
from dataclasses import dataclass, field
from typing import Dict, List

@dataclass
class Product:
    name: str
    cost: float      # wholesale cost
    price: float     # selling price
    category: str

@dataclass
class Machine:
    id: str
    location: str
    inventory: Dict[str, int] = field(default_factory=dict)
    capacity: int = 100
    daily_traffic: int = 50  # estimated potential customers
    commission_rate: float = 0.10  # location share

class VendingBusiness:
    def __init__(self, starting_cash: float = 5000.0):
        self.cash = starting_cash
        self.products = {
            "Water": Product("Water", 0.40, 1.50, "drink"),
            "Soda": Product("Soda", 0.60, 2.00, "drink"),
            "Chips": Product("Chips", 0.50, 1.75, "snack"),
            "Protein Bar": Product("Protein Bar", 1.20, 3.00, "healthy"),
            "Energy Drink": Product("Energy Drink", 1.00, 2.75, "drink"),
        }
        self.machines: List[Machine] = []
        self.history = []

    def add_machine(self, location: str, traffic: int = 50):
        mid = f"M{len(self.machines)+1}"
        m = Machine(id=mid, location=location, daily_traffic=traffic)
        # Initial stock
        for p in self.products:
            m.inventory[p] = 20
        self.machines.append(m)
        print(f"Added machine {mid} at {location}")

    def simulate_day(self):
        day_revenue = 0.0
        day_cogs = 0.0
        for m in self.machines:
            for _ in range(m.daily_traffic):
                if random.random() < 0.15:  # purchase probability
                    product_name = random.choice(list(self.products.keys()))
                    if m.inventory.get(product_name, 0) > 0:
                        prod = self.products[product_name]
                        m.inventory[product_name] -= 1
                        day_revenue += prod.price
                        day_cogs += prod.cost
        commission = day_revenue * 0.10
        net = day_revenue - day_cogs - commission
        self.cash += net
        self.history.append({
            "revenue": day_revenue,
            "net": net,
            "cash": self.cash
        })
        return day_revenue, net

    def report(self):
        print("\n=== Grokbot Vending Report ===")
        print(f"Cash on hand: ${self.cash:.2f}")
        for m in self.machines:
            print(f"\nMachine {m.id} @ {m.location}")
            for p, qty in m.inventory.items():
                status = "LOW" if qty < 5 else "OK"
                print(f"  {p}: {qty} ({status})")
        if self.history:
            avg_net = sum(h["net"] for h in self.history) / len(self.history)
            print(f"\nAverage daily net (recent): ${avg_net:.2f}")

    def grokbot_advice(self):
        print("\n=== Grokbot Advice ===")
        for m in self.machines:
            low = [p for p, q in m.inventory.items() if q < 5]
            if low:
                print(f"Restock soon at {m.location}: {', '.join(low)}")
            else:
                print(f"{m.location}: Inventory healthy.")
        print("Tip: High-traffic offices love protein bars + energy drinks. Gyms prefer healthy options.")
        print("Consider dynamic pricing during peak hours for +10-15% revenue.")

if __name__ == "__main__":
    biz = VendingBusiness(starting_cash=3000)
    biz.add_machine("Office Park Break Room", traffic=80)
    biz.add_machine("Apartment Lobby", traffic=40)

    print("Running 7-day simulation...")
    for day in range(1, 8):
        rev, net = biz.simulate_day()
        print(f"Day {day}: Revenue ${rev:.2f} | Net ${net:.2f}")

    biz.report()
    biz.grokbot_advice()
    print("\nSimulation complete. Supervised by Grokbot.")
