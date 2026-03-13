"""
DECLARE a, d, num : INTEGER
DECLARE found : BOOLEAN

SET found := FALSE

READ num
READ d

WHILE num > 0
    a := num MOD 10

    IF a == d THEN
        found := TRUE
        BREAK
    END IF

    num := num / 10
END WHILE

IF found == TRUE THEN
    PRINT "PRESENT"
ELSE
    PRINT "NOT"
END IF
"""

num = int(input("Enter number: "))
d = int(input("Enter digit to search: "))

found = False

while num > 0:
    a = num % 10

    if a == d:
        found = True
        break

    num = num // 10

if found:
    print("PRESENT")
else:
    print("NOT")