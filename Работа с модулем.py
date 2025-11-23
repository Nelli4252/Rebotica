import turtle

Okno = turtle.Screen()
Okno.setup(800,600)
pyla = turtle.Turtle(shape="turtle")
pyla.pen(pencolor="red",pensize=10)

pyla.forward(150)
pyla.left(90)
pyla.forward(170)
pyla.left(90)
pyla.forward(150)
pyla.left(90)
pyla.forward(170)

pyla.pencolor("pink")
pyla.circle(180,steps=5)
pyla.pencolor("green")
pyla.circle(180)

pyla.up()
pyla.right(90)
pyla.forward(90)
pyla.down()
pyla.circle(-60)
pyla.circle(60)




turtle.mainloop()