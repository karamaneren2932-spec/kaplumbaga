"""import turtle

# Ekranı ayarlama
screen = turtle.Screen()
screen.bgcolor("red")  # Bayrağın kırmızı zemin rengi


# Yıldız ve ay çizme fonksiyonu
def draw_star(x, y, size):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.begin_fill()
    turtle.fillcolor("white")
    for i in range(5):
        turtle.forward(size)
        turtle.right(144)
    turtle.end_fill()


def draw_moon(x, y, radius):
    turtle.penup()
    turtle.goto(x, y - radius)  # Ayın başlangıç noktasını ayarlıyoruz
    turtle.pendown()
    turtle.begin_fill()
    turtle.fillcolor("white")
    turtle.circle(radius)
    turtle.end_fill()


# Ana program
def draw_turkish_flag():
    turtle.speed(3)
    turtle.hideturtle()

    # Ay-yıldız yerleştirme
    draw_moon(-70, 50, 50)  # Ayı çiz
    draw_star(-100, 100, 20)  # Yıldızı çiz

    # Bayrak çizimini bitir
    turtle.done()


# Çizimi başlat
draw_turkish_flag()"""
