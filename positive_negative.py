"""
DECLARE num : INTEGER
READ num

IF num >= 0 THEN
    PRINT "Positive"
ELSE
    PRINT "Negative"
END IF
"""




num = int(input("Enter number: "))

if num >= 0:
    print("Positive")
else:
    print("Negative")