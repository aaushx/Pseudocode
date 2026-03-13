"""
DECLARE num, i : INTEGER

READ num

FOR i := 1 TO 10
    PRINT num * i
END FOR
"""


num = int(input("Enter number: "))

for i in range(1, 11):
    print(num * i)