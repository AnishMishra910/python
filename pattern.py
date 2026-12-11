def pattern(n):
    if n==0:
        return
    print("a" * n)
    pattern(n-1)
    pattern(3)