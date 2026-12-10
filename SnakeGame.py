import random

user = int(input("Please select one opetion \n 0: Snake\n 1: Water\n 2: Gun\n"))
choices = [0,1,2]
possibility = {
    0 : ['D','W','L'],
    1 : ['L','D','W'],
    2 : ['W','L','D']
}
choice_names = {
    0: "Snake",
    1: "Water",
    2: "Gun"
}
if(not user in choices):
    print("Invalid input")
else:
    computer = random.choice(choices)
    print("You selected:", choice_names[user])
    print("Computer selected:", choice_names[computer])
    result = possibility[user][computer]
    if result == 'D':
        print("Ohhh!!! It's Draw.")
    elif result == 'L':
        print("Sorry!!! You lose the game.")
    elif result == 'W':
        print("Congratulation!!!! You are the winner!")