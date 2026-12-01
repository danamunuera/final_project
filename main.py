"""Part 1: run the Airbnb market simulation and save the graphs."""
import random

import matplotlib.pyplot as plt

from final_project.city import City

STEPS = 180  # 15 years x 12 months
AREA_RATES = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}
# One colour per area (blue, yellow, green, red)
AREA_COLORS = {0: "#257de0", 1: "#f2a600", 2: "#008a17", 3: "#ec4647"}


def run_simulation(pay_asking_price):
    """Build the city, run it for 180 months and return it."""
    random.seed(42)  # same seed every time, so the results are reproducible
    city = City(size=10, area_rates=AREA_RATES, pay_asking_price=pay_asking_price)
    city.initialize()
    for month in range(STEPS):
        city.iterate()
    return city


def get_sales(city):
    """Return two lists: the year and the price (in millions) of every sale."""
    years = []
    prices = []
    for place in city.places:
        for step, price in place.price.items():
            if step > 0:  # step 0 is the starting price, not a sale
                years.append(step / 12)
                prices.append(price / 1_000_000)
    return years, prices


def plot_graph1(city):
    """Bar chart: final wealth of each host, sorted, coloured by home area."""
    hosts = []  # each item is (wealth, area)
    for host in city.hosts:
        value = 0
        for pid in host.assets:
            prices = city.places[pid].price
            value += prices[max(prices)]  # latest sale price of the place
        hosts.append((host.profits + value, host.area))
    hosts.sort()  # smallest wealth first

    plt.figure(figsize=(12, 6))
    for area in range(4):  # one call per area, so each gets a legend entry
        positions = [i for i in range(len(hosts)) if hosts[i][1] == area]
        heights = [hosts[i][0] / 1_000_000 for i in positions]
        plt.bar(positions, heights, color=AREA_COLORS[area], label=f"Area {area}")
    plt.title("Final wealth of each host after 15 years")
    plt.xlabel("Hosts (sorted from poorest to richest)")
    plt.ylabel("Wealth (millions)")
    plt.legend(title="Area of origin", loc="upper left")
    plt.savefig("reports/graph1.png", dpi=200)
    plt.close()


def plot_graph2(city, title, filename, ymax):
    """Scatter plot: price of every sale over the 15 years."""
    years, prices = get_sales(city)
    start_max = max(place.price[0] for place in city.places) / 1_000_000

    plt.figure(figsize=(10, 6))
    plt.scatter(years, prices, s=10, color="#257de0",
                label=f"{len(prices)} sales (highest: {max(prices):.1f} million)")
    plt.axhline(start_max, color="gray", linestyle="--",
                label=f"Highest starting price ({start_max:.1f} million)")
    plt.ylim(0, ymax)  # same scale in v0 and v1, so they can be compared
    plt.title(title)
    plt.xlabel("Year of the simulation")
    plt.ylabel("Sale price (millions)")
    plt.legend(loc="upper left")
    plt.savefig(filename, dpi=200)
    plt.close()


# Original rules (v0): buyers offer all their profits
city_v0 = run_simulation(pay_asking_price=False)
plot_graph1(city_v0)
ymax = 1.05 * max(get_sales(city_v0)[1])
plot_graph2(city_v0, "Original rule: buyers offer all their profits",
            "reports/graph2_v0.png", ymax)

# Modified rules (v1): buyers offer only the asking price
city_v1 = run_simulation(pay_asking_price=True)
plot_graph2(city_v1, "Modified rule: buyers offer the asking price",
            "reports/graph2_v1.png", ymax)