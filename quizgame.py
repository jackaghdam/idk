print("Welcome to the quiz")

playing = input("Do you want to start the quiz?").lower()

if playing != "yes":
    quit()

print("Lets play bhai..")
score = 0
total_questions = 4

answer = input("What does YBA stand for? ").lower()
if answer == "your bizarre adventure":
    print ('Correct!')
else: print("Incorrect..")
score += 1

answer = input("Who is the original main protagonist of the Yakuza series? ").lower()
if answer == "kazuma kiryu":
    print ('Correct!')
else: print("Incorrect..")
score += 1

answer = input("What is the Friendly People Club mascot named? ").lower()
if answer == "frienduck":
    print ('Correct!')
else: print("Incorrect..")
score += 1

answer = input("Fill in the blank: Lies of... ? ").lower()
if answer == "":
    print ('Correct!')
else: print("Incorrect..")
score += 1

print("Calculating your score...")

import time
time.sleep(5)

print("You got " + str(score) + " questions correct!")
print ("You got " + str((score/4) * 100) + "%.")


if score == total_questions:
    print("This means you won!")