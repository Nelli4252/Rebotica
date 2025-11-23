import turtle

Okno = turtle.Screen()
Okno.setup(1000,750)
pyla = turtle.Turtle(shape="turtle")
pyla.pen(pencolor="white",pensize=1)
Okno.bgcolor("black")

whiTIK = ["white","silver","grey","DimGray"]
pyla.hideturtle()
pyla.speed(30)
for x in range(73):
    pyla.pencolor(whiTIK[x%4])
    pyla.circle(x*2.5)
    pyla.left(5)


Okno.title("Улиточка")




turtle.mainloop()