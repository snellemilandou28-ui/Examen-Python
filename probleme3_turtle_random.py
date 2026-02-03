import turtle
import random

screen = turtle.Screen()
screen.setup(width=800, height=800)
turtle.speed(0) 

def dessiner_carre(taille):
    for _ in range(4):
        turtle.forward(taille)
        turtle.left(90)

def dessiner_triangle(taille):
    for _ in range(3):
        turtle.forward(taille)
        turtle.left(120)

def dessiner_cercle(taille):
    turtle.circle(taille / 2)


n = -1
while not (0 <= n <= 9):
    try:
        n = int(input("Combien de formes voulez-vous dessiner (0-9) ? "))
    except ValueError:
        print("Veuillez entrer un nombre entier.")

for i in range(n):

    taille = random.randint(20, 150)
    x = random.randint(-300, 300)
    y = random.randint(-300, 300)
    
    couleurs = ["red", "blue", "green", "yellow", "purple", "orange", "pink"]
    couleur = random.choice(couleurs)
    
    
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    

    turtle.color(couleur)
    turtle.begin_fill()
    
    
    forme = random.choice(["carre", "triangle", "cercle"])
    
    if forme == "carre":
        dessiner_carre(taille)
    elif forme == "triangle":
        dessiner_triangle(taille)
    else:
        dessiner_cercle(taille)
        
    turtle.end_fill()

print("Dessin terminé !")
turtle.done()