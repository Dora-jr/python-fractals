import turtle
import math  # На всякий случай, хотя не используется


def draw_hilbert():
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.color('white')

    # Начальная позиция — ближе к центру, с учётом роста кривой
    t.penup()
    t.goto(-300, 250)  # Смещение влево и вверх, чтобы квадрат оказался по центру
    t.pendown()

    # Начальный поворот — 0 градусов (вправо, стандарт для Хилберта)
    t.setheading(0)

    def hilbert(length, depth, direction=1):
        if depth == 0:
            return

        t.right(90 * direction)
        hilbert(length, depth - 1, -direction)
        t.forward(length)
        t.left(90 * direction)
        hilbert(length, depth - 1, direction)
        t.forward(length)
        hilbert(length, depth - 1, direction)
        t.left(90 * direction)
        t.forward(length)
        hilbert(length, depth - 1, -direction)
        t.right(90 * direction)

    # Оптимальные параметры для окна 800x600
    hilbert(12, 7)  # Глубина 7 даёт квадрат ~600x600 пикселей


if __name__ == "__main__":
    import main

    main.run_fractal(draw_hilbert, "Тест: Хилберт")