import myModule
import sys
import random
import os

#Start program
counter = 0
capital_name =list()
capital= random.choice(myModule.capitals_europe)
capital_len = len(capital[1])
#capital "_______"
for n in range(capital_len):
    capital_name.append("_")

#
sys.stdout.write("\n")
#The loop begins
flag_bonus = False
while counter <= capital_len:
    flag = False
    sys.stdout.write(myModule.ASCII_ART)
    #Progress bar
    for n in range(counter):
        sys.stdout.write("\033[41m \033[0m"*3)
    for n in range(capital_len-counter+1):
         sys.stdout.write("\033[47m \033[0m" * 3)
    #Counter
    progress = " Attempt: "+str(counter)+"/"+str(capital_len+1)
    sys.stdout.write(progress)
    myModule.print_newline(2)
    sys.stdout.write(f"WHAT IS THE CAPITAL OF: {capital[0]}?")
    myModule.print_newline(3)
    sys.stdout.write("CAPITAL TO GUESS: ")      
    sys.stdout.write("".join(capital_name))
    myModule.print_newline(1)
    #Verify
    if not "_" in capital_name:
        os.system('cls' if os.name == 'nt' else 'clear')
        break

    #metti qui il codice bonus
    if flag_bonus == False:
        randomLetter = random.choice(capital[1])
        for n in range(capital_len):
            if capital[1][n] == randomLetter:
               capital_name[n] = randomLetter
               flag = True
               flag_bonus = True
    else:
        letter = input("Guess a letter: ")
        #Put code here
        for n in range(capital_len):
            if capital[1][n].lower() == letter.lower():
                capital_name[n] = letter
                flag = True
            
    if flag != True:
        counter += 1
    os.system('cls' if os.name == 'nt' else 'clear')

#sys.stdout.flush()
#Verify complete name
if not "_" in capital_name:
    print(myModule.Win)
    print(myModule.sorriso)
    print(f"The capital of {capital[0]} is: " + "".join(capital_name)+"\n")
else:
    print(myModule.Lost)
    print(f"The capital of {capital[0]} is: {capital[1]}")
print("GAME OVER")
input("Press enter to close the application")