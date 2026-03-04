import turtle
import random

screen = turtle.Screen()
screen.setup(width=1323, height=837)
screen.bgpic("background.gif")

screen.register_shape("sizedchicken.gif")
screen.register_shape("CAR.gif")
screen.register_shape("CAR2.gif")
screen.register_shape("CAR3.gif")
screen.register_shape("log.gif")

car_shapes = ["CAR.gif", "CAR2.gif", "CAR3.gif"]

RIVER_Y = 150
RIVER_THRESHOLD = 40
LOG_SPEED = 6

character = turtle.Turtle()
character.shape("sizedchicken.gif")
character.penup()
character.goto(0, -screen.window_height()/2 + 50)

# --- Cars ---
car1 = turtle.Turtle()
car1.shape(car_shapes[random.randint(0, 2)])
car1.penup()
car1.goto(-screen.window_width()/2, 290)

car2 = turtle.Turtle()
car2.shape(car_shapes[random.randint(0, 2)])
car2.penup()
car2.goto(-screen.window_width()/2, -50)

car3 = turtle.Turtle()
car3.shape(car_shapes[random.randint(0, 2)])
car3.penup()
car3.goto(-screen.window_width()/2, -280)

# --- Log ---
log = turtle.Turtle()
log.shape("log.gif")
log.penup()
log.goto(-screen.window_width()/2, RIVER_Y)

car_speed = 10
game_running = True
score = 0
river_frames = 0  # counts how many frames chicken has been in river without log

# Score display
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.color("white")
score_display.goto(-screen.window_width()/2 + 20, screen.window_height()/2 - 40)
score_display.write(f"Score: {score}", font=("Arial", 24, "bold"))

def update_score():
    global score, car_speed
    score += 1
    car_speed = min(10 + (score // 5) * 2, 30)
    score_display.clear()
    score_display.write(f"Score: {score}", font=("Arial", 24, "bold"))

def check_collision(car):
    x_threshold = 60
    y_threshold = 30
    return (abs(character.xcor() - car.xcor()) < x_threshold and
            abs(character.ycor() - car.ycor()) < y_threshold)

def is_on_log():
    return (abs(character.xcor() - log.xcor()) < 70 and
            abs(character.ycor() - log.ycor()) < 25)

def is_in_river():
    return abs(character.ycor() - RIVER_Y) < RIVER_THRESHOLD

def game_over():
    global game_running
    game_running = False

    character.hideturtle()
    car1.hideturtle()
    car2.hideturtle()
    car3.hideturtle()
    log.hideturtle()

    message = turtle.Turtle()
    message.hideturtle()
    message.penup()
    message.color("red")
    message.goto(0, 60)
    message.write("GAME OVER", align="center", font=("Arial", 64, "bold"))
    message.goto(0, -20)
    message.write(f"Final Score: {score}", align="center", font=("Arial", 36, "normal"))
    message.goto(0, -80)
    message.write("Press R to Restart", align="center", font=("Arial", 28, "normal"))

def restart_game():
    if not game_running:
        screen.clearscreen()
        with open(__file__) as f:
            exec(f.read())

def move_log():
    if not game_running:
        return

    global river_frames

    right_edge = screen.window_width()/2 + 50
    left_start = -screen.window_width()/2 - 50

    new_x = log.xcor() + LOG_SPEED
    if new_x > right_edge:
        log.hideturtle()
        log.setx(left_start)
        log.showturtle()
    else:
        log.setx(new_x)

    if is_in_river():
        if is_on_log():
            river_frames = 0  # reset drowning counter
            # Carry the chicken with the log
            character.setx(character.xcor() + LOG_SPEED)
        else:
            river_frames += 1
            # Only drown after 3 frames — prevents instant death on entry
            if river_frames > 3:
                game_over()
                return
    else:
        river_frames = 0  # reset when they leave the river

    screen.ontimer(move_log, 50)

def move_cars():
    if not game_running:
        return

    right_edge = screen.window_width()/2 + 50
    left_start = -screen.window_width()/2 - 50

    for car in [car1, car2, car3]:
        x = car.xcor() + car_speed
        if x > right_edge:
            car.hideturtle()
            car.shape(car_shapes[random.randint(0, 2)])
            car.setx(left_start)
            car.showturtle()
        else:
            car.setx(x)

        if check_collision(car):
            game_over()
            return

    screen.ontimer(move_cars, 50)

move_cars()
move_log()

def move_left():
    if game_running:
        character.setx(character.xcor() - 20)

def move_right():
    if game_running:
        character.setx(character.xcor() + 20)

def move_up():
    if not game_running:
        return
    step = 20
    top_edge = screen.window_height()/2
    bottom_edge = -screen.window_height()/2

    new_y = character.ycor() + step
    if new_y >= top_edge:
        character.hideturtle()
        character.sety(bottom_edge + 50)
        character.showturtle()
    else:
        character.sety(new_y)

    update_score()

def move_down():
    if game_running:
        character.sety(character.ycor() - 20)

screen.listen()
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(restart_game, "r")

turtle.mainloop()