import turtle as t
import random as r
colors = ("red","green","blue")
while True:
    random = r.randint(0,2)
    t.color(colors[random])
    t.left(100)
    t.forward(100)
    t.speed(10)
   
    
