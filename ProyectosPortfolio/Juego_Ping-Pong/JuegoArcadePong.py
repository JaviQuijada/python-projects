import turtle

# Crear ventana
ventana = turtle.Screen()
ventana.title("Juego Ping-Pong")
ventana.bgcolor("white")
ventana.setup(width=800, height=600)
ventana.tracer(0)

# Fondo personalizado
ventana.bgpic("mesa_800x600.gif")

# Registrar imágenes de paletas (GIF)
ventana.register_shape("paletanegra_resized.gif")
ventana.register_shape("paletaroja_resized.gif")
ventana.register_shape("paletanegra_resized_arriba.gif")
ventana.register_shape("paletanegra_resized_abajo.gif")
ventana.register_shape("paletaroja_resized_arriba.gif")
ventana.register_shape("paletaroja_resized_abajo.gif")


# Puntuación
score_a = 0
score_b = 0

# Paleta A (Izquierda)
paleta_a = turtle.Turtle()
paleta_a.speed(0)
#paleta_a.shape("circle")
#paleta_a.color("black")
#paleta_a.shapesize(stretch_wid=5, stretch_len=1)
paleta_a.shape("paletanegra_resized.gif")  # Imagen personalizada
paleta_a.penup()
paleta_a.goto(-350, 0)

# Paleta B (Derecha)
paleta_b = turtle.Turtle()
paleta_b.speed(0)
#paleta_b.shape("circle")
#paleta_b.color("red")
#paleta_b.shapesize(stretch_wid=5, stretch_len=1)
paleta_b.shape("paletaroja_resized.gif")  # Imagen personalizada
paleta_b.penup()
paleta_b.goto(350, 0)

# Pelota
pelota = turtle.Turtle()
pelota.speed(0)
pelota.shape("circle")
pelota.color("white")
pelota.penup()
pelota.goto(0, 0)
pelota.dx = 0.2
pelota.dy = 0.2

# Marcador
marcador = turtle.Turtle()
marcador.speed(0)
marcador.color("blue")
marcador.penup()
marcador.hideturtle()
marcador.goto(0, 260)
marcador.write("Jugador A: 0  Jugador B: 0", align="center", font=("Courier", 24, "normal"))

# Funciones de movimiento
def paleta_a_arriba():
    y = paleta_a.ycor()
    if y < 250:
        paleta_a.sety(y + 20)
    paleta_a.shape("paletanegra_resized_arriba.gif")
    

def paleta_a_abajo():
    y = paleta_a.ycor()
    if y > -240:
        paleta_a.sety(y - 20) 
    paleta_a.shape("paletanegra_resized_abajo.gif")
       
    
def paleta_b_arriba():
    y = paleta_b.ycor()
    if y < 250:
        paleta_b.sety(y + 20)
    paleta_b.shape("paletaroja_resized_arriba.gif")


def paleta_b_abajo():
    y = paleta_b.ycor()
    if y > -240:
        paleta_b.sety(y - 20)  
    paleta_b.shape("paletaroja_resized_abajo.gif")



# Teclado
ventana.listen()
ventana.onkeypress(paleta_a_arriba, "w")
ventana.onkeypress(paleta_a_abajo, "s")
ventana.onkeypress(paleta_b_arriba, "Up")
ventana.onkeypress(paleta_b_abajo, "Down")

# Bucle principal
while True:
    ventana.update()
    
    # Movimiento de la pelota
    pelota.setx(pelota.xcor() + pelota.dx)
    pelota.sety(pelota.ycor() + pelota.dy)

    # Bordes arriba/abajo
    if pelota.ycor() > 250:
        pelota.sety(250)
        pelota.dy *= -1

    if pelota.ycor() < -250:
        pelota.sety(-250)
        pelota.dy *= -1

    # Pasa por el lado derecho
    if pelota.xcor() > 390:
        pelota.goto(0, 0)
        pelota.dx *= -1
        score_a += 1
        marcador.clear()
        marcador.write(f"Jugador A: {score_a}  Jugador B: {score_b}", align="center", font=("Courier", 24, "normal"))

    # Pasa por el lado izquierdo
    if pelota.xcor() < -390:
        pelota.goto(0, 0)
        pelota.dx *= -1
        score_b += 1
        marcador.clear()
        marcador.write(f"Jugador A: {score_a}  Jugador B: {score_b}", align="center", font=("Courier", 24, "normal"))

    # Colisión con paleta B
    if (340 < pelota.xcor() < 350) and (paleta_b.ycor() - 50 < pelota.ycor() < paleta_b.ycor() + 50):
        pelota.setx(340)
        pelota.dx *= -1

    # Colisión con paleta A
    if (-350 < pelota.xcor() < -340) and (paleta_a.ycor() - 50 < pelota.ycor() < paleta_a.ycor() + 50):
        pelota.setx(-340)
        pelota.dx *= -1
