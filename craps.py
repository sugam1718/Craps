from random import randint

status=None
money=1000

while True:
    if money<0: 
        money=0

    print(f"You  have ${money}")
    gamble=input("Enter the bet amount(Enter end if you want to stop!):")
    if gamble.lower()=="end":
        exit()

    while True:
        if not gamble.isnumeric():
            gamble=input("Enter correct amount!(Enter end if you want to stop!)")
            if gamble.lower()=="end":
                exit()

        elif int(gamble)>money:
            print("Insufficient Funds!")
            gamble=input("Enter end if you want to stop!")
            if gamble.lower()=="end":
                exit()

        else:
            break

    gamble=int(gamble)

    while True:
        
        number=randint(1,11)
        input("Press enter to roll!")
        print(number)
        if number== (7 or 11):
            status=True
            break
        elif number == (2 or 3 or 12): 
            status=False
            break
        else:
            win=number
            print(f"The point is {win}")
            input("Press enter to roll:")
            
            while True:
                number=randint(1,11)
                if number==win:
                    status=True
                    print(number)
                    break
                elif number==7:
                    status=False
                    print(number)
                    break
                print(number,end="")
                input("")
            break

    if status:
        money+=gamble
        print("You win!")

    else:
        money-=gamble
        print("You lose!")