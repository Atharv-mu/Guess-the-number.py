# Guess the number

# Rules 

#1) Range = 1-50
#2) Chances - 5
#3) Hint = bigger number(message)
#4) Hint = smaller number(message)
#5) Tell the original number to user (Lost-original no)

import random
random_number = random.randint(1,50)

for chance in range (1,6,1):
 guess = int(input(f"chances:{chance},Enter the number between 1-50"))
    if(guess == random_number):
        print("Congrats, You won")
        break
    elif(guess > random_number):
        print("Sorry,your no is greater") 
    else:
        print("Sorry,your no is smaller")  
else:
    print(f"Ohh sorry!,you lost orginal number was",{random_number})
        
        



