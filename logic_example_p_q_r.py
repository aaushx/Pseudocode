"""
DECLARE p, q, r : INTEGER

SET q := 13

FOR each p from 1 to 4
    r := q MOD p
    p := p + 5
    q := p + r
END FOR

r := q / 5

PRINT q, r
"""

q = 13
p = 1

while p <= 4:
    r = q % p
    p = p + 5
    q = p + r

r = q // 5

print("q =", q)
print("r =", r)

#OUTPUT - 6,1