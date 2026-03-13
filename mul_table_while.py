"""
DECLARE num, i : INTEGER

READ num
SET i := 1

WHILE i <= 10
    PRINT num * i
    INCREMENT i
END WHILE
"""


num = int(input("Enter number: "))
i = 1

while i <= 10:
    print(num * i)
    i += 1