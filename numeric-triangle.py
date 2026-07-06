# Takes n as input
# Calculates nos of rowas as input r(r+1)/2 = n
# Prints a continuous right aligned pyramid
# From 1 to n
# If n cannot form a pyramid it forms a pyramid of max possible number less than n
n = int(input("Enter a number: "))
i = 1
r = int((-1 + (8*n+1)**0.5)/2 ) #Using Quadratic Formula
for row in range (1, r+1):
    for col in range(row):
        print(i , end =" ")
        i +=1
    print()