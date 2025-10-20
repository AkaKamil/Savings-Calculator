from time import sleep

def daymonthchoice():
    answer = input("Would you like to know how much that would be per month?: ").lower()
    return answer

def weekyearchoice():
    answer1 = input("Would you like to know how much that would be per year?").lower()
    return answer1

def welcome():
    print("Welcome to Kamil's savings calculator")
    sleep(1)
    choice = input("Would you like to deposit money per day, week or month?: ").lower()
    sleep(1)
    
    while True:
        if choice == "day":
            choice2= float(input(f"How much will you be saving per {choice}: £"))
            sevenday = float(choice2)*7
            sleep(1)
            print(f"You will be saving £{sevenday:.2f} per week")
            sleep(1)
            monthfromday = float(sevenday)*4
            
            answer = daymonthchoice()
            if answer == "yes":
                sleep(1)
                print(f"You would be saving £{monthfromday:.2f} per month")
                sleep(1)
                print("Thank you for using Kamil's savings calculator")
                break
            elif answer == "no":
                sleep(1)
                print("Thank you for using Kamil's savings calculator")
                break
            else:
                print("please choose yes or no")
                

        elif choice == "week":
            choice3 = float(input(f"How much will you be depositing a {choice}?: £"))
            fourweek = float(choice3)*4
            sleep(1)
            print(f"You will be saving £{fourweek:.2f} per month")
            sleep(1)
            yearfromweek = float(fourweek)*12

            answer1 = weekyearchoice()
            if answer1 == "yes":
                sleep(1)
                print(f"You will be saving £{yearfromweek:.2f} per year")
                sleep(1)
                print("Thank you for using Kamil's savings calculator")
                break
            elif answer1 =="no":
                sleep(1)
                print("Thank you for using Kamil's savings calculator")
                break
            else:
                print("please choose yes or no")
            break

        elif choice == "month":
            choice4 = float(input(f"How much will you be depositing per {choice}?: £"))
            twelvemonth=float(choice4)*12
            sleep(1)
            print(f"You will be saving £{twelvemonth:.2f} per year")
            sleep(1)
            print("Thank you for using Kamil's savings calculator")
            break
        else:
            sleep(1)
            print("Please choose one of the following options: day, week, or month.")
            


welcome()
