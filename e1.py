# Predict, then check: 7 / 2, 7 // 2, -7 // 2, 7 % 3, divmod(17, 5), 2 ** 100

def main():
    print(7 / 2) # Prediction: 3.5 | Output: 3.5
    print(7 // 2) # Prediction: 3 | Output: 3
    print(-7 // 2) # Prediction: -3 | Output: -4 (Forgot -ve is inverse)
    print(7 % 3) # Prediction: 1 | Output: 1
    print(divmod(17, 5)) # Prediction: [3, 2] | Output: (3, 2) – returns a tuple, not a list
    print(2 ** 100) # Prediction: 1.2676506002×10³⁰ | Output: 1267650600228229401496703205376
    

main()