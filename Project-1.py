import random

'''
1-Rock
-1-Paper
0-Sissors
'''
computer=random.choice([1,-1,0])
youstr=input("Enter s-sissors,p-paper,r-rock:")
youdict = {"r":1,"p":-1,"s":0}
revdict = {1:"rock",-1:"paper",0:"sissors"}

you=youdict[youstr]

print(f"You chose {revdict[you]}\ncomputer chose {revdict[computer]}")

if(computer == you):
    print("Its a draw")

else:
    if(computer == 1 and you == -1 ):
        print("You win!!")
    elif(computer == 1 and you == 0 ):
        print("You Lose!")
    elif(computer == -1 and you == 1 ):
        print("You Lose!")
    elif(computer == -1 and you == 0 ):
        print("You win!!")
    elif(computer == 0 and you == 1 ):
        print("You win!!")
    elif(computer == 0 and you == -1 ):
        print("You lose!")

    else:
        print("something wait wrong!!!")
    

    

    


