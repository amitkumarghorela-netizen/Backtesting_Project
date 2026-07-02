from pyxirr import xirr


class Portfolio:

    def __init__(self):

        self.total_units = 0.0
        self.total_investment = 0.0
        self.cashflows = []

    # ----------------------------

    def buy(self, date, price, amount):

        units = amount / price

        self.total_units += units
        self.total_investment += amount

        self.cashflows.append(
            (
                date,
                -amount
            )
        )

        return units

    # ----------------------------

    def portfolio_value(self, last_price):

        return self.total_units * last_price

    # ----------------------------

    def profit(self, last_price):

        return self.portfolio_value(last_price) - self.total_investment

    # ----------------------------

    def calculate_xirr(self, last_date, last_price):

        cashflows = self.cashflows.copy()

        cashflows.append(
            (
                last_date,
                self.portfolio_value(last_price)
            )
        )

        dates = [i[0] for i in cashflows]
        amounts = [i[1] for i in cashflows]

        return xirr(dates, amounts)