# Split Rs 100 among 3 with floats and round(x, 2). Show the missing paisa.

def main():
    share = round(100 / 3, 2)
    total = round(share * 3, 2)
    missing = round(100 - total, 2)
    print("Each person pays:", share) # 33.33
    print("Total:", total) # 99.99
    print("Missing:", missing) # 0.01 (1 paisa)

main()
