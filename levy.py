import turtle
import math


def draw_levy():
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.color('cyan')

    # Начальная позиция — ближе к центру, с учётом роста кривой
    t.penup()
    t.goto(-150, -100)  # Смещение влево и вниз для компенсации роста вверх-вправо
    t.pendown()

    # Начальный поворот — 0 градусов (горизонтально), потом стандартный left(45)
    t.setheading(0)
    t.left(45)  # Классический стартовый поворот Леви

    def levy_c_curve(length, depth):
        if depth == 0:
            t.forward(length)
            return

        t.left(45)
        levy_c_curve(length / math.sqrt(2), depth - 1)
        t.right(90)
        levy_c_curve(length / math.sqrt(2), depth - 1)
        t.left(45)

    # Оптимальные параметры для окна 800x600
    levy_c_curve(480, 14)


if __name__ == "__main__":
    import main

    main.run_fractal(draw_levy, "Тест: Леви")