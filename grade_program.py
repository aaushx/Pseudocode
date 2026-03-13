"""
DECLARE cd, pm, dbms, ml : REAL
DECLARE per : REAL

READ cd, pm, dbms, ml

per := (cd + pm + dbms + ml) / 4

IF per > 90 THEN
    PRINT "A+"
ELSE IF per >= 80 THEN
    PRINT "A"
ELSE IF per >= 70 THEN
    PRINT "B+"
ELSE IF per >= 60 THEN
    PRINT "B"
ELSE IF per >= 50 THEN
    PRINT "C"
ELSE IF per >= 40 THEN
    PRINT "D"
ELSE
    PRINT "F"
END IF

"""


cd = float(input("Enter CD marks: "))
pm = float(input("Enter PM marks: "))
dbms = float(input("Enter DBMS marks: "))
ml = float(input("Enter ML marks: "))

per = (cd + pm + dbms + ml) / 4

if per > 90:
    print("A+")
elif per >= 80:
    print("A")
elif per >= 70:
    print("B+")
elif per >= 60:
    print("B")
elif per >= 50:
    print("C")
elif per >= 40:
    print("D")
else:
    print("F")