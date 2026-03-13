"""
DECLARE num : INTEGER
READ num

IF num MOD 2 = 0 THEN
    PRINT "Even"
ELSE
    PRINT "Odd"
END IF
"""



num = int(input("Enter number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")