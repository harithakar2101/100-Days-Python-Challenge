n = int(input("Enter a number: "))
i = 0
while i < 100:
    if n == 2 ** i:
        print("Result: True")
        break
    i = i + 1
else:
    print("Result: False")
