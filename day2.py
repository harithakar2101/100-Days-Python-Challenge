a = [4, 7, 2, 7, 5]
b = list(set(a))
b.sort(reverse=True)
print("The second largest value in the list is:", b[1])
