"""
DECLARE num, a, b : INTEGER
SET b := 0

READ num

WHILE num > 0
    a := num MOD 10
    b := b * 10 + a
    num := num / 10
END WHILE

PRINT b
"""


num = int(input("Enter number: "))
b = 0

while num > 0:
    a = num % 10
    b = b * 10 + a
    num = num // 10

print("Reverse =", b)