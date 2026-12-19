from decimal import Decimal, ROUND_HALF_UP

PAISA = Decimal("0.01")

def to_money(value):
    return Decimal(value).quantize(PAISA, rounding=ROUND_HALF_UP)

def add_tax_and_tip(bill, tax_percent, tip_percent):
    tax = Decimal(tax_percent) / 100
    after_tax = to_money(bill * (1 + tax))
    tip = Decimal(tip_percent) / 100
    return to_money(after_tax * (1 + tip))

result = add_tax_and_tip(Decimal("1000"), "16", "10")
print(f"Total with 16% tax and 10% tip: Rs {result}")  # Rs 1276.00