"""
DECLARE x : INTEGER
READ x

CASE OF x
1 : PRINT "One"
2 : PRINT "Two"
3 : PRINT "Three"
4 : PRINT "Four"
OTHERWISE : PRINT "Wrong"
END CASE

"""


x = int(input("Enter number: "))

if x == 1:
    print("One")
elif x == 2:
    print("Two")
elif x == 3:
    print("Three")
elif x == 4:
    print("Four")
else:
    print("Wrong")