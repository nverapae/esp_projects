a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
print(a)
cutoff = int(input("Enter number:"))
print("The new list is " + str([x for x in a if x < cutoff]))