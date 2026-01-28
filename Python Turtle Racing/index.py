import turtle
import time

WIDTH, HEIGHT = 500, 500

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

racers = get_number_of_racers()

racer = turtle.Turtle()
racer.speed(1)
racer.penup()
racer.shape('turtle')
racer.color('red')
racer.forward(100)
racer.left(90)
racer.pendown()
racer.forward(100)
racer.right(90)
racer.backward(100)

racer2 = turtle.Turtle()
racer2.speed(5)
racer2.penup()
racer2.shape('turtle')
racer2.color('blue')
racer2.forward(150)
racer2.left(90)
racer2.pendown()
racer2.forward(150)
racer2.right(90)
racer2.backward(150)


time.sleep(5)
