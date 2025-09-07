import turtle

def koch_snowflake(t, level, size):
    if level == 0:
        t.forward(size)
        return

    koch_snowflake(t, level - 1, size / 3)
    t.left(60)
    koch_snowflake(t, level - 1, size / 3)
    t.right(120)
    koch_snowflake(t, level - 1, size / 3)
    t.left(60)
    koch_snowflake(t, level - 1, size / 3)


def draw_koch_snowflake(recursion_level: int):
    screen = turtle.Screen()
    screen.title("Koch Snowflake")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.color("blue")
    t.pensize(2)

    t.penup()
    t.goto(-150, 90)
    t.pendown()

    size = 300
    for _ in range(3):
        koch_snowflake(t, recursion_level, size)
        t.right(120)

    t.hideturtle()
    screen.mainloop()


def main():
    try:
        recursion_level = int(input("Enter the level of recursion for the Koch snowflake: "))
        if recursion_level < 0:
            print("Recursion level must be a non-negative integer.")
            return
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    draw_koch_snowflake(recursion_level)


if __name__ == "__main__":
    main()