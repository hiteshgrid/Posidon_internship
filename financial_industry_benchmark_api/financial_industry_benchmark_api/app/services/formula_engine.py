class FormulaEngine:
    def safe_divide(self, numerator, denominator):
        if numerator is None or denominator in (None, 0): return None
        return numerator / denominator

    def calculate_metrics(self, d):
        current_assets = d.get("current_assets")
        inventory = d.get("inventory")
        current_liabilities = d.get("current_liabilities")
        ev = d.get("enterprise_value")
        ebitda = d.get("ebitda")
        debt = d.get("total_debt")
        fcf = d.get("free_cash_flow")
        revenue = d.get("revenue")
        equity = d.get("shareholders_equity")
        net_income = d.get("net_income")
        gross_profit = d.get("gross_profit")
        return {
            "quick_ratio": self.safe_divide((current_assets - inventory) if current_assets is not None and inventory is not None else None, current_liabilities),
            "ev_ebitda": self.safe_divide(ev, ebitda),
            "debt_ebitda": self.safe_divide(debt, ebitda),
            "fcf_revenue": self.safe_divide(fcf, revenue),
            "fcf_ebitda": self.safe_divide(fcf, ebitda),
            "fcf_ev": self.safe_divide(fcf, ev),
            "roe": self.safe_divide(net_income, equity),
            "gross_margin": self.safe_divide(gross_profit, revenue),
            "ebitda_margin": self.safe_divide(ebitda, revenue),
        }
