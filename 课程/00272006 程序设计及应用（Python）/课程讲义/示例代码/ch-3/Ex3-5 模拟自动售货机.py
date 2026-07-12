#Ex1-7-2.py - Draws a square spiral
import turtle
t = turtle.Pen()			# 设置小海龟画笔
turtle.bgcolor("black")	# 设置绘图区的背景色为黑色
colors=["red","yellow","blue","green"]		#绘图过程中会轮换出现的颜色
for x in range(100):
    t.pencolor(colors[x%4])		#设置画笔颜色
    t.circle(x)					#画圆
    t.left(90)

