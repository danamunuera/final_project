import random


class Place:
    """Represent an Airbnb listing in the simulated city."""
    def __init__(self, place_id, host_id, city):
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        """Initialize neighbours, area, nightly rate and price history."""
        n = self.city.size
        x = self.place_id % n
        y = self.place_id // n

        neighbours = [(x-1, y-1), (x, y-1), (x+1, y-1),
                      (x-1, y  ),           (x+1, y  ),
                      (x-1, y+1), (x, y+1), (x+1, y+1)]

        neighbours = [i + j*n for i, j in neighbours
                      if 0 <= i < n and 0 <= j < n]

        self.neighbours = neighbours
        self.area = (x >= n/2) + 2 * (y >= n/2)

        # Assign a random nightly rate based on the area
        min_rate, max_rate = self.city.area_rates[self.area]
        self.rate = random.randint(min_rate, max_rate)

        # Initialize the property transaction price history
        self.price = {0: 900 * self.rate}

    def update_occupancy(self):
        """Update the monthly occupancy of the listing."""

        # Get the nightly rates of all listings in the same area
        area_rates = [place.rate for place in self.city.places
                      if place.area == self.area]

        # Calculate the average nightly rate in the area
        mean_rate = sum(area_rates) / len(area_rates)

        # Assign occupancy depending on the nightly rate
        if self.rate > mean_rate:
            self.occupancy = random.randint(5, 15)
        else:
            self.occupancy = random.randint(10, 20)