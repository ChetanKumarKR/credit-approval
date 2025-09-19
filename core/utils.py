from decimal import Decimal

def nearest_lakh(value):
    try:
        v = float(value)
    except:
        v = 0.0
    return int(round(v / 100000.0)) * 100000

def calculate_monthly_installment(P, annual_rate_percent, n_months):
    P = float(P)
    r = (float(annual_rate_percent) / 100.0) / 12.0
    if n_months <= 0:
        return 0.0
    if r == 0:
        return round(P / n_months, 2)
    emi = P * r * (1 + r) ** n_months / ((1 + r) ** n_months - 1)
    return round(emi, 2)
