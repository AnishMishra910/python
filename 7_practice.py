n = int(input("Enter the number: "))
try:
    if n<0:
        raise ValueError("Negative value is not allowed")
    else:
        multiplication = [n*i for i in range(1, 11)]
        print(f"The multiplication table of {n} is: {multiplication}")
finally:
    print("Thank you")
    