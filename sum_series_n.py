"""
DECLARE num : INTEGER
DECLARE sum : INTEGER

SET sum := 0

READ num

FOR i := 1 TO num
    sum := sum + i
END FOR

PRINT sum
"""

num = int(input("Enter number: "))

sum = 0

for i in range(1, num + 1):
    sum = sum + i

print("Sum =", sum)