# import random #random library is a library jo ki random no.(it can generate anything) generate karvaati hai within the range

# number = random.randint(1,100) #randint hume random integers value dega within the range

# count = 0
# while True:  #we make our loop as Infinite loop using 'while true'
#     count += 1
#     user = int(input("Enter your number:"))
#     if user == number:
#         print("YUPEEEEEE!!!! YOU WON!!")
#         print(f"You took {count} chances to win!")
#         break

#     elif user > number:
#         print("Too high!! Guess low.")

#     elif user < number:
#         print("Too low!! Guess high.")


"""User have only 5 chances and if those chances are over either he will win or lose."""

# import random 

# number = random.randint(1,100) 
# count =  0
# print("You have only 5 chances to guess the number!")

# while count < 5:  
#     count += 1
#     user = int(input("Enter your number:"))
#     if user == number:
#         print("YUPEEEEEE!!!! YOU WON!!")
#         print(f"You took {count} chances to win!")
#         break

#     elif user > number:
#         print("Too high!! Guess low.")

#     elif user < number:
#         print("Too low!! Guess high.")

# print(f"OOPPSIIEEEEE!!!!! YOU LOST !!! The actual number is{number}")




#STREAMLIT - We use it to make user interface
 #CLI - command line interface - aisa code jo terminal par code run karaye


import random 

number = random.randint(1, 100) 
count = 0
won = False  # Track the game status

print("You have only 5 chances to guess the number!")

while count < 5:  
    count += 1
    user = int(input("Enter your number: "))
    
    if user == number:
        print("YUPEEEEEE!!!! YOU WON!!")
        print(f"You took {count} chances to win!")
        won = True  # Player won!
        break
    elif user > number:
        print("Higher!! Guess low.")
    elif user < number:
        print("Lower !! Guess high.")

# Only print this if the player didn't win
if not won:
    print(f"OOPPSIIEEEEE!!!!! YOU LOST !!! The actual number was {number}")

