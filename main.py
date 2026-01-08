import turtle
from tree import draw_tree
from dragon import draw_dragon
from levy import draw_levy
from hilbert import draw_hilbert
import sys


def run_fractal(func, title):
    """Запускает фрактал в отдельном окне и возвращает управление после закрытия"""
    print(f"\nРисую: {title}...")
    print("→ Закройте окно, чтобы вернуться в меню.")

    try:
        # Настраиваем экран
        turtle.setup(width=800, height=600)
        turtle.title(title)
        turtle.bgcolor('black')
        turtle.speed(0)
        turtle.hideturtle()
        turtle.tracer(0, 0)  # Быстрое рисование

        # Рисуем фрактал
        func()

        turtle.update()      # Показываем результат
        turtle.done()        # Запускаем mainloop() — ждём действий пользователя

    except turtle.Terminator:
        # Пользователь закрыл окно крестиком
        pass
    except Exception as e:
        print(f"Ошибка при рисовании: {e}")
    finally:
        # В любом случае пытаемся очистить состояние для следующего запуска
        try:
            turtle.bye()  # Корректно закрываем окно, если оно ещё открыто
        except:
            pass


def show_menu():
    print("\n" + "=" * 40)
    print("   ФРАКТАЛЫ НА TURTLE — МЕНЮ")
    print("=" * 40)
    print("1. Улучшенное фрактальное дерево")
    print("2. Драконова кривая")
    print("3. Кривая Леви C")
    print("4. Кривая Хилберта")
    print("5. Запустить ВСЕ фракталы по очереди")
    print("0. Выход")
    print("=" * 40)


def run_all():
    fractals = [
        ("Улучшенное фрактальное дерево", draw_tree),
        ("Драконова кривая", draw_dragon),
        ("Кривая Леви C", draw_levy),
        ("Кривая Хилберта", draw_hilbert),
    ]

    for title, func in fractals:
        run_fractal(func, title)


def main():
    while True:
        show_menu()
        choice = input("Выберите вариант (0-5): ").strip()

        if choice == '1':
            run_fractal(draw_tree, "Улучшенное фрактальное дерево")
        elif choice == '2':
            run_fractal(draw_dragon, "Драконова кривая")
        elif choice == '3':
            run_fractal(draw_levy, "Кривая Леви C")
        elif choice == '4':
            run_fractal(draw_hilbert, "Кривая Хилберта")
        elif choice == '5':
            run_all()
        elif choice == '0':
            print("Пока! Спасибо за просмотр фракталов 😊")
            break
        else:
            print("Неверный выбор, попробуйте ещё раз.")


if __name__ == "__main__":
    main()