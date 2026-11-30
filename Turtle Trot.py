
from turtle import Turtle, Screen
import random

# Set up the screen
screen = Screen()
screen.setup(width=600, height=400)
screen.title("Timmy's Turtle Race!")

# Create the turtles
colors = ["red", "blue", "green", "orange", "purple", "yellow"]
turtles = []

# Starting positions
positions = [125, 75, 25, -25, -75, -125]

for i in range(6):
    racer = Turtle()
    racer.shape("turtle")
    racer.color(colors[i])
    racer.penup()
    racer.goto(-250, positions[i])
    turtles.append(racer)

# Draw the finish line
line = Turtle()
line.hideturtle()
line.penup()
line.goto(230, 180)
line.pendown()
line.right(90)
line.forward(360)

# Start the race
winner = None

while winner is None:

    for racer in turtles:

        distance = random.randint(1, 10)
        racer.forward(distance)

        if racer.xcor() >= 230:
            winner = racer.pencolor()
            break

# Announce the winner
announcement = Turtle()
announcement.hideturtle()
announcement.penup()
announcement.goto(0, 0)
announcement.write(
    f"{winner.upper()} TURTLE WINS!",
    align="center",
    font=("Arial", 20, "bold")
)

print(f"The winner is {winner.upper()} turtle!")

screen.exitonclick()
