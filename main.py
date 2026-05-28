import random

def otp_genrator():
    otp = random.randint(1000, 9999)
    print(f"yus buddy!! here is your otp {otp}: ")

saved_num = None
user_num = int(input("Enter Your Number : "))

otp = otp_genrator
user_otp = otp_genrator

if(saved_num == user_num):
    otp_genrator()

elif(saved_num != user_num):
    print("please enter the number you have registerd the account ")

else:
    print('something went wrong! , contact the devloper ')

if(otp == user_otp):
    print(f"glad you're back user!{saved_num}")

elif():
    print('''You're otp isn't valid!! enter the correct otp ''')

else:
    print("something went wrong! , contact the devloper ")


