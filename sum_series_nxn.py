"""
DECLARE num : INTEGER
DECLARE sqr : INTEGER

SET sqr := 0

READ num

FOR i := 1 TO num
    sqr := sqr + (i * i)
END FOR

PRINT sqr
"""

num = int(input("Enter number: "))

sqr = 0

for i in range(1, num + 1):
    sqr = sqr + (i * i)

print("Sum of squares =", sqr)