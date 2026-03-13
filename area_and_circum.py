"""
DECLARE radius : REAL
CONSTANT pi := 3.14
DECLARE area : REAL
DECLARE circum : REAL

READ radius

area := pi * radius * radius
circum := 2 * pi * radius

PRINT area
PRINT circum

"""





pi = 3.14
radius = float(input("Enter radius: "))

area = pi * radius * radius
circum = 2 * pi * radius

print("Area =", area)
print("Circumference =", circum)