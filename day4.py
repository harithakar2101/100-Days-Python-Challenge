print("Smallest even multiple")
n = int(input("Enter a number: "))
arr = []
for i in range(1, 2*n+1):
    if i % 2 == 0 and i % n == 0:
        arr.append(i)
print("The smallest even multiple is:", min(arr))
