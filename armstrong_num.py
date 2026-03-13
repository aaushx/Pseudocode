"""
DECLARE num, a, b, n : INTEGER
SET b := 0

READ num
n := num

WHILE num > 0
    a := num MOD 10
    b := b + a*a*a
    num := num / 10
END WHILE

IF b = n THEN
    PRINT "Armstrong"
ELSE
    PRINT "Not Armstrong"
END IF
"""

num = int(input("Enter number: "))
n = num
b = 0

while num > 0:
    a = num % 10
    b = b + a*a*a
    num = num // 10

if b == n:
    print("Armstrong")
else:
    print("Not Armstrong")