try:
    with open ("1.txt", 'r') as file:
        print(file.read())
except Exception as e:
    print(e)
