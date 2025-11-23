import turtle

Okno = turtle.Screen()
Okno.setup(1000,750)
pyla = turtle.Turtle(shape="turtle")
pyla.pen(pencolor="yellow",pensize=10,fillcolor="yellow")
pyla.begin_fill()
pyla.circle(100)
pyla.end_fill()

pyla.begin_fill()
pyla.pen(pencolor="blue",pensize=1,fillcolor="blue")
pyla.down()
pyla.left(90)
pyla.forward(50)
pyla.right(90)
pyla.forward(210)
pyla.right(90)
pyla.forward(115)
pyla.right(90)
pyla.forward(420)
pyla.right(90)
pyla.forward(115)
pyla.right(90)
pyla.forward(210)
pyla.end_fill()

#pyla.hideturtle()

pyla.home()

pyla.clear()

color = ["red","cyan","yellow","green"]
Okno.bgcolor("black")

pyla.speed(30)
for x in range(300):
    pyla.pencolor(color[x%4])
    pyla.circle(x*2.5)
    pyla.right(90)
#print("30,100,20,180,90,120,1.[5]")









turtle.mainloop()