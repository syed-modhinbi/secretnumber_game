import random
secret_number=random.randint(1,100)
while True:
    guess=int(input("Enter user guessing number b/w 1 and 100: "))
    if guess==secret_number:
        print("Congratulations your guessing correct")
        break
    elif guess<secret_number:
        print("Too low. Try Again!")
    else:
        print("too High. Try Again")
    
