class Host:
    """Represent the owner of one or more listings in the simulated city."""

    def __init__(self, host_id, place, city, profits=0):
        """Initialize a Host instance with an initial property and funds."""
        self.host_id = host_id
        self.city = city
        self.profits = profits

        self.area = place.area
        self.assets = set([place.place_id])

    def update_profits(self):
        """Increase available funds based on monthly income from owned listings."""
        for pid in self.assets:
            place = self.city.places[pid]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        """Identify affordable neighboring properties and generate purchase bids."""
        # Collect all unique neighboring listings not currently owned by this host
        opportunities = set()
        for pid in self.assets:
            place = self.city.places[pid]
            for neighbor_id in place.neighbours:
                if neighbor_id not in self.assets:
                    opportunities.add(neighbor_id)

        # Evaluate each opportunity against current available profits
        bids = []
        for pid in opportunities:
            opp_place = self.city.places[pid]
            # Retrieve the most recent sale price from the property's price history
            last_step = max(opp_place.price.keys())
            ask_price = opp_place.price[last_step]

            if self.profits >= ask_price:
                # Original rule (v0): the buyer offers ALL of its profits
                #     bid_price = self.profits
                # Modified rule (v1): the buyer offers only the asking price
                if self.city.pay_asking_price:
                    bid_price = ask_price
                else:
                    bid_price = self.profits

                bids.append({
                    'place_id': pid,
                    'seller_id': opp_place.host_id,
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,
                    'bid_price': bid_price,
                })

        return bids