"""
DECLARE num, a, d, cnt : INTEGER
SET cnt := 0

READ num
READ d

WHILE num > 0
    a := num MOD 10

    IF a = d THEN
        INCREMENT cnt
    END IF

    num := num / 10
END WHILE

PRINT cnt
"""

num = int(input("Enter number: "))
d = int(input("Enter digit: "))

cnt = 0

while num > 0:
    a = num % 10
    if a == d:
        cnt += 1
    num = num // 10

print("Count =", cnt)