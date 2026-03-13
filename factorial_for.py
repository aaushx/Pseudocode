"""
DECLARE num, i, fact : INTEGER
READ num

SET fact := 1

FOR i := num TO 1 STEP -1
    fact := fact * i
END FOR

PRINT fact
"""

num = int(input("Enter number: "))
fact = 1

for i in range(num, 0, -1):
    fact = fact * i

print("Factorial =", fact)