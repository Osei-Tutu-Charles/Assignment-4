correctPassword = "secret"
userAttempt = ""
attemptsLeft = 3
while attemptsLeft > 0 and userAttempt != correctPassword :
    userAttempt = input("Enter password (Attemps left: " + str(attemptsLeft) + "):")
    attemptsLeft -= 1
if userAttempt == correctPassword:
    print("Access Granted!")
else :
    print("Access Denied!")
       