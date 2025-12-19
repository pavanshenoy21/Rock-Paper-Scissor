import random

rock='''
    --------
---'    ----)
        (-----)
        (-----)
        (----)
---,__(---)

'''

paper='''  
    ________
---'    ____)____
          _______)
          ________)
          _______)
---.___________)
'''

scissor='''
    _______
---'    ____)____
           ______)
        __________)
        (____)
----.___(___)
'''
list=[rock,paper,scissor]
comp=random.randint(0,2)


cont="y"
win=0
count=0
while cont=="y":
    userinp=int(input("Enter 0 for rock, 1 for paper and 2 for scissor:"))
    print("You chose\n", list[userinp])
    print("Computer chose\n", list[comp])
    count+=1
    if 0>userinp>2:
        print("Enter valid numbers!")
    elif userinp==0 and comp==2:
        print("You Win :)")
        win+=1
        print(f"You won {win} of {count} matches")
    elif userinp==2 and comp==0:
        print("You Lose :(")
        print(f"You won {win} of {count} matches")
    elif comp>userinp:
        print("You lose :(")
        print(f"You won {win} of {count} matches")
    elif userinp>comp:
        print("You win :)")
        win+=1
        print(f"You won {win} of {count} matches")
    elif userinp==comp:
        print("Its a draw")
        print(f"You won {win} of {count} matches")
    cont=input("Do you want to continue?(y/n):")



