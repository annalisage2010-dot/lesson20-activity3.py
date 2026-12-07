n = int(input("Enter any number(try 10,5,100): "))
input("one loop:One step at a time. Press enter to run")
for i in range(n):
    pass
print("  n =", n, " steps =", n, " ->  0(n) linear time")

input("Two nested loop: runs n x n times. Press enter to run")
for i in range(n):
    for j in range(n):
        pass
print("  n =", n, " steps =", n*n, " ->  0(n^2) quadratic time")