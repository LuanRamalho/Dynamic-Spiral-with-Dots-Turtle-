import turtle
import math
import colorsys

# Configuração inicial da tartaruga
t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")
turtle.colormode(255)

# Loop para desenhar os pontos coloridos
for i in range(300):
    # Converte a cor HSV para RGB
    color = colorsys.hsv_to_rgb(i/300, 1, 1)
    t.pencolor(int(color[0]*255), int(color[1]*255), int(color[2]*255))
    
    t.penup()
    r = i * 0.5
    t.goto(r * math.cos(i * math.pi / 30), r * math.sin(i * math.pi / 30))
    t.pendown()
    
    t.dot(i % 10 + 5)

# Finaliza o desenho
turtle.done()
