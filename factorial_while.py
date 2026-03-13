"""
DECLARE num, fact, i : INTEGER

READ num
SET fact := 1
SET i := num

WHILE i > 0
    fact := fact * i
    DECREMENT i
END WHILE

PRINT fact
"""

num = int(input("Enter number: "))

fact = 1
i = num

while i > 0:
    fact = fact * i
    i -= 1

print("Factorial =", fact)