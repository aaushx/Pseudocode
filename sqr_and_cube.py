"""
DECLARE x : INTEGER
DECLARE y : INTEGER
DECLARE sqr : INTEGER
DECLARE cube : INTEGER

READ x
READ y

sqr := x * x
cube := y * y * y

PRINT sqr
PRINT cube
"""




x = int(input("Enter x: "))
y = int(input("Enter y: "))

sqr = x * x
cube = y * y * y

print("Square =", sqr)
print("Cube =", cube)