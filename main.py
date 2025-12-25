from tkinter import *
import random

# --- НАЛАШТУВАННЯ ---
GAME_WIDTH = 700
GAME_HEIGHT = 700
SPEED = 200  # Трохи повільніше (чим більше число, тим повільніше)
SPACE_SIZE = 50  # Розмір клітинки
BODY_PARTS = 3  # Довжина змії
SNAKE_COLOR = "#00FF00"
FOOD_COLOR = "#FF0000"
BACKGROUND_COLOR = "#000000"


class Snake:
    def __init__(self):
        self.body_size = BODY_PARTS
        self.coordinates = []
        self.squares = []

        # СТАРТ ПО ЦЕНТРУ: Розраховуємо середину екрану
        start_x = int(GAME_WIDTH / 2 / SPACE_SIZE) * SPACE_SIZE
        start_y = int(GAME_HEIGHT / 2 / SPACE_SIZE) * SPACE_SIZE

        # Створюємо тіло змії вертикально по центру
        for i in range(0, BODY_PARTS):
            # i * SPACE_SIZE віднімаємо від Y, щоб хвіст "висів" зверху, а голова була знизу
            self.coordinates.append([start_x, start_y - (i * SPACE_SIZE)])

        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tag="snake")
            self.squares.append(square)


class Food:
    def __init__(self):
        # Генеруємо їжу так, щоб вона потрапляла чітко в сітку
        x = random.randint(0, int(GAME_WIDTH / SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0, int(GAME_HEIGHT / SPACE_SIZE) - 1) * SPACE_SIZE

        self.coordinates = [x, y]
        canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tag="food")


def next_turn(snake, food):
    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    # Оновлюємо координати голови
    snake.coordinates.insert(0, [x, y])
    square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)
    snake.squares.insert(0, square)

    # Перевірка на їжу
    if x == food.coordinates[0] and y == food.coordinates[1]:
        global score
        score += 1
        label.config(text="Рахунок: {}".format(score))
        canvas.delete("food")
        food = Food()
    else:
        # Видаляємо хвіст
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    # Перевірка на зіткнення
    if check_collisions(snake):
        game_over()
    else:
        global game_loop_id
        game_loop_id = window.after(SPEED, next_turn, snake, food)


def change_direction(new_direction):
    global direction

    if new_direction == 'left':
        if direction != 'right':
            direction = new_direction
    elif new_direction == 'right':
        if direction != 'left':
            direction = new_direction
    elif new_direction == 'up':
        if direction != 'down':
            direction = new_direction
    elif new_direction == 'down':
        if direction != 'up':
            direction = new_direction


def check_collisions(snake):
    x, y = snake.coordinates[0]

    # Стіни
    if x < 0 or x >= GAME_WIDTH:
        return True
    elif y < 0 or y >= GAME_HEIGHT:
        return True

    # Власний хвіст
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True

    return False


def game_over():
    canvas.create_text(canvas.winfo_width() / 2, canvas.winfo_height() / 2,
                       font=('consolas', 50), text="GAME OVER", fill="red", tag="gameover")
    canvas.create_text(canvas.winfo_width() / 2, canvas.winfo_height() / 2 + 60,
                       font=('consolas', 20), text="Натисніть ПРОБІЛ для рестарту", fill="white", tag="gameover")


def restart_game(event=None):
    global snake, food, score, direction, game_loop_id

    # Якщо гра вже йде - не перезапускати
    # Але тут просто видаляємо все і починаємо заново
    canvas.delete(ALL)

    score = 0
    direction = 'down'
    label.config(text="Рахунок: {}".format(score))

    snake = Snake()
    food = Food()

    # Скасовуємо попередній цикл, якщо він був, щоб гра не прискорювалася
    try:
        window.after_cancel(game_loop_id)
    except NameError:
        pass

    next_turn(snake, food)


# --- ВІКНО ---
window = Tk()
window.title("Змійка")
window.resizable(False, False)

score = 0
direction = 'down'

label = Label(window, text="Рахунок: 0", font=('consolas', 40))
label.pack()

canvas = Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
canvas.pack()

# Центрування вікна на моніторі
window.update_idletasks()  # Важливо для правильного розрахунку розмірів
width = window.winfo_width()
height = window.winfo_height()
x = (window.winfo_screenwidth() // 2) - (width // 2)
y = (window.winfo_screenheight() // 2) - (height // 2)
window.geometry('{}x{}+{}+{}'.format(width, height, x, y))

# Керування
window.bind('<Left>', lambda event: change_direction('left'))
window.bind('<Right>', lambda event: change_direction('right'))
window.bind('<Up>', lambda event: change_direction('up'))
window.bind('<Down>', lambda event: change_direction('down'))
window.bind('<space>', restart_game)  # Пробіл для рестарту

# --- ЗАПУСК ---
# Це змушує вікно гри стати активним одразу, щоб клавіатура працювала
window.focus_force()

snake = Snake()
food = Food()

next_turn(snake, food)

window.mainloop()