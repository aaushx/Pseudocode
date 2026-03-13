"""
READ num
n := num

WHILE num > 0
    a := num MOD 10
    b := b * 10 + a
    num := num / 10
END WHILE

IF b = n THEN
    PRINT "Palindrome"
ELSE
    PRINT "Not Palindrome"
END IF
"""


num = int(input("Enter number: "))
n = num
b = 0

while num > 0:
    a = num % 10
    b = b * 10 + a
    num = num // 10

if b == n:
    print("Palindrome")
else:
    print("Not Palindrome")