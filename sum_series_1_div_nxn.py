"""
DECLARE n, i : INTEGER
DECLARE sum : REAL

SET sum := 0
READ n

FOR i := 1 TO n
    sum := sum + 1/(i*i)
END FOR

PRINT sum
"""

n = int(input("Enter n: "))
sum = 0

for i in range(1, n + 1):
    sum += 1 / (i * i)

print("Sum =", sum)