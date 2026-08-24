from app.services.formula_engine import FormulaEngine

def test_metrics():
    d = {"current_assets": 120, "inventory": 20, "current_liabilities": 50,
         "enterprise_value": 500, "ebitda": 100, "total_debt": 200,
         "free_cash_flow": 40, "revenue": 400, "net_income": 30,
         "shareholders_equity": 150, "gross_profit": 200}
    m = FormulaEngine().calculate_metrics(d)
    assert m["quick_ratio"] == 2
    assert m["ev_ebitda"] == 5
    assert m["ebitda_margin"] == 0.25
