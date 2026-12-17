# Add 16% sales tax before the tip. Rs 1000 should give Rs 1276.00.
from decimal import ROUND_HALF_UP, Decimal

PAISA = Decimal("0.01")

def to_money(value):
    return Decimal(value).quantize(PAISA, rounding=ROUND_HALF_UP)

def add_tax(bill, tax_percent):
    tax = Decimal(tax_percent) / 100
    return to_money(bill * (1 + tax))

def add_tip(bill, tip_percent):
    tip = Decimal(tip_percent) / 100
    return to_money(bill * (1 + tip))

def main():
    with_tax = add_tax(Decimal("1000"), "16") # 1160.00
    total = add_tip(with_tax, "10") # 1276.00
    print("Rs", total)

main()
