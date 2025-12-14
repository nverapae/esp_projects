num_terms = int(input("How many Fibonacci numbers would you like to generate? "))
out_list = [0]
x = 1
while num_terms > 1:
    out_list.append(x)
    x += out_list[-2]
    num_terms -= 1

print("The Fibonacci Sequence is: ", end = '')
print(*out_list, sep = ", ")