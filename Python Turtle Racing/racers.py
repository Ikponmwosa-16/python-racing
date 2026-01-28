import turtle
import time
import random

WIDTH, HEIGHT = 800, 700
COLORS = ['red', 'blue', 'green', 'brown', 'orange',
          'black', 'yellow', 'pink', 'purple', 'cyan']

screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.title('Turtle Racing!')

def get_number_of_racers():
    while True:
        racers = input('Enter the number of racers (2 - 10): ')

        if not racers.isdigit():
            print('Input is not numeric... Try Again!')
            continue

        racers = int(racers)

        if 2 <= racers <= 10:
            return racers
        else:
            print('Number not in range 2-10. Try Again!')

def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)

    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH//2 + (i + 1) * spacingx, -HEIGHT//2 + 20)
        racer.pendown()
        turtles.append(racer)

    return turtles

def race(colors):
    turtles = create_turtles(colors)

    while True:
        for racer in turtles:
            racer.forward(random.randint(1, 20))

            _, y = racer.pos()
            if y >= HEIGHT // 2 - 10:
                return colors[turtles.index(racer)]

racers = get_number_of_racers()

random.shuffle(COLORS)
colors = COLORS[:racers]

winner = race(colors)
print(f"The winner is: {winner}")

time.sleep(5)

