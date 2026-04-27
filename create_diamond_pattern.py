n = 5
for i in range(n):
    print(" " * (n - i - 1), end='')
    for j in range((i*2)+1):
        print("*", end = '')
    print("")

for i in range(n-2, -1, -1):
    print(" " * (n - i - 1), end='') 
    for j in range((i*2)+1):
        print("*", end = '')
    print("")


