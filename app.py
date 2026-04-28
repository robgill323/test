name = input("Enter your name: ")
minutes_left = int(input("Minutes left before school starts: "))
commute_time = int(input("Commute time in minutes: "))

if commute_time > minutes_left:
    print(f"{name}, you are likely to be late. Leave immediately!")
else:
    print(f"{name}, you can make it on time. Get ready and go!")