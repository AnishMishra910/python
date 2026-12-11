try:
    n = int(input("Enter the number: "))
except ValueError:
    print("Please enter an integer.")

else:
    try:
        if n < 0:
            raise ValueError("Negative value is not allowed.")

        table = [n * i for i in range(1, 11)]

        with open("multiplication_table.txt", "a") as file:
            file.write(str(table) + "\n")

        print("Table saved successfully.")

    except ValueError as e:
        print("Error:", e)