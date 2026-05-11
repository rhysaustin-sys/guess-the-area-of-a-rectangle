#guess the area of a rectangle 5/11/2026
#this game will ask the user for a height and widthet of a rectangle and then ask them to geuss the area of the rectangle, the goal
#is to get the area right this helps the user practice calculating the area of a rectangle
#asking the user for the length of the rectangle
length = float(input("Enter the length of the rectangle: "))
#asking the user for the width of the rectangle
width = float(input("Enter the width of the rectangle: "))
#letting the computer calculate the area of the rectangle
area = length * width
#asking the user to guess the area of the rectangle
area_guess = float(input("Guess the area of the rectangle: "))
if area_guess == area:
    print("Congratulations! You guessed the area right!")
else:    print("Sorry, that's not correct. The area of the rectangle is: ", area)