from turtle import Turtle, Screen
import random

game_is_on = False
screen = Screen()
screen.setup(700, 450)
user_guess = screen.textinput("Make your bet", "Which turtle is gonna win ?: \nred / blue / green / pink / chocolate / purple").lower()

colors = ["red", "blue", "green", "pink", "chocolate", "purple"]
turtle_name =[]
y_position = 100
for turtles in range(6):
    turtle = Turtle("turtle")
    turtle.penup()
    turtle.goto(-330,y_position)
    turtle.color(colors[turtles])
    y_position -= 35
    turtle_name.append(turtle)

if user_guess :
    game_is_on = True

while game_is_on :
    for turtle in turtle_name:
        if turtle.xcor() > 330:
            winner_turtle = turtle.pencolor()
            if user_guess == winner_turtle :
                print(f"You won. {user_guess} turtle wins.")
            else:
                print(f"you lose. {winner_turtle} turtle wins the race.")
            game_is_on = False


        distance = random.randint(0,11)
        turtle.fd(distance)

screen.exitonclick()
