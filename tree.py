import turtle
import random


def draw_tree():
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()

    t.penup()
    t.goto(0, -250)
    t.pendown()
    t.left(90)  # Смотрим вверх

    def tree(length, depth):
        if depth == 0:
            return

        t.pensize(max(1, depth / 2))

        if depth > 5:
            t.color("brown")
        else:
            t.color("green")

        t.forward(length)

        pos = t.position()
        heading = t.heading()

        # Левая ветка
        t.left(25)
        tree(length * 0.75, depth - 1)

        # Правая ветка
        t.setposition(pos)
        t.setheading(heading)
        t.right(25)
        tree(length * 0.75, depth - 1)

        # Возврат в исходную точку
        t.setposition(pos)
        t.setheading(heading)

        # Случайные листья на концах
        if depth <= 3:
            t.color("darkgreen")
            for _ in range(3):
                t.forward(random.randint(5, 15))
                t.backward(random.randint(5, 15))
                t.left(120)

    tree(120, 10)


if __name__ == "__main__":
    # Для тестирования файла отдельно
    import main

    main.run_fractal(draw_tree, "Тест: Дерево")