# Explain why Decimal(0.1) and Decimal("0.1") print different values.
from decimal import Decimal

def main():
    print(Decimal(0.1)) # 0.1 is a float, and as you mentioned 0.1 has no exact representation in binary so it has garbage values proceeding it
    print(Decimal("0.1")) # the string is read exactly as written, so it stays 0.1

main()
