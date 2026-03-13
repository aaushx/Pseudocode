"""
DECLARE uid : STRING
DECLARE pass : STRING

READ uid
READ pass

IF uid = "TIT" THEN
    IF pass = "TIT" THEN
        PRINT "Welcome"
    ELSE
        PRINT "Invalid Password"
    END IF
ELSE
    PRINT "Invalid UID"
END IF
"""


uid = input("Enter user id: ")
password = input("Enter password: ")

if uid == "TIT":
    if password == "TIT":
        print("Welcome")
    else:
        print("Invalid Password")
else:
    print("Invalid UID")