#Ex1-7-1.py - Draws a square spiral
import turtle
t = turtle.Pen()    
# range(100)产生0-99共100个数，for循环遍历这100个数，即重复执行100次
for x in range(100):		
    t.forward(x)			# 缩进的#6-7行为被重复执行的语句
    t.left(90)

