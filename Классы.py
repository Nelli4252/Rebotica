class TV:
    color = "black"
    size = 125
    smarttv = True
    def on(self):
        print("Привет зритель!")






tv1 = TV()
tv2 = TV()
print(tv1.color,tv1.size,tv1.smarttv)
print(tv2.color,tv2.size,tv2.smarttv)
tv2.color = "grey"
print(tv1.color,tv1.size,tv1.smarttv)
print(tv2.color,tv2.size,tv2.smarttv)

tv2.on()