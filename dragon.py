import turtle
import math


def draw_dragon():
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.color('yellow')

    # Начальная позиция — ближе к центру, с учётом роста кривой
    t.penup()
    t.goto(-100, 50)  # Смещение влево и немного вверх
    t.pendown()

    # Начальный поворот — 45 градусов вверх-вправо для лучшей симметрии
    t.setheading(45)

    def dragon(length, depth, direction=1):
        if depth == 0:
            t.forward(length)
            return

        t.right(45 * direction)
        dragon(length / math.sqrt(2), depth - 1, 1)
        t.left(90 * direction)
        dragon(length / math.sqrt(2), depth - 1, -1)
        t.right(45 * direction)

    # Оптимальные параметры для окна 800x600
    dragon(500, 14)


if __name__ == "__main__":
    import main

    main.run_fractal(draw_dragon, "Тест: Дракон")