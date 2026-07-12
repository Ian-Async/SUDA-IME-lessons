import numpy as np
import matplotlib.pyplot as plt
X = np.array([np.ones(100),np.random.rand(100)])#将x输出为两行一百列的数组，第一行全是一，第二行为0到1的随机数
y = np.dot([4, 3], X) + np.random.rand(100)#将一维向量[4,3]与数组X进行矩阵乘法计算，得出一行一百列的数组，里面的每一个元素加上0到1之间的随机数
plt.scatter(X[1, :], y)#在X数组中获取从1开始后面的字符，并将获取之后的X数组与y数组作为数据点，输入图表
plt.figure(1)#创造一个名为Figure 1的图表
plt.xlabel("x")#显示横坐标轴的名称为x
plt.ylabel("y")#显示横坐标轴的名称为y

print(X.shape)#显示数组X的数组形状
print(y.shape)#显示数组y的数组形状
print('gradient descent start')#显示'gradient descent start
alpha = 0.01#设定学习率alpha
num_iter = 300#设定迭代次数iter
theta = np.random.randn(2)#初始化参数theta为任意值 （维度：2*1）

loss_history = np.zeros(num_iter)#定义loss_history为一行一千列浮点数0的数组
theta_history = np.zeros((num_iter, 2))#定义theta_history为一千行两列浮点数的数组
m = len(y)#定义m为数组y的长度
for i in range(num_iter):#给i赋值从0到1000，不包含1000
    idx = i%m#定义idx为i%m
    X_sample = X[:,idx]#定义X_sample为数组x的idx列
    y_pred = np.dot(theta, X_sample)#定义y_pred为theta和X_sample的矩阵乘法计算结果
    theta = theta - alpha*np.dot((y_pred - y[idx]), X_sample.T)#定义梯度函数，对theta进行迭代，每次减小alpha*（（y_pred - y[idx]）和X_sample转置的矩阵乘积）
    loss = 1/2 * np.sum(np.square(y_pred - y[idx]))#定义损失曲线函数，损失函数为1/2*（y_pred - y[idx]）的平方的和
    theta_history[i, :] = theta#将theta_history的第一行的值变为theta
    loss_history[i] = loss#将loss_history的第一列的值变为loss
    if i%100 == 1:#如果i是整除100的数
        print('theta is',theta)#输出theta is ‘theta的值’
        print('current loss is',loss)#输出current loss is ‘loss的值’

print(theta)#显示theta
y_pred = np.dot(theta, X)#定义y_pred为数组theta和数组X的矩阵运算结果
plt.plot(X[1, :], y_pred,color='r')#在X数组中获取从1开始后面的字符，并将获取之后的X数组与y_pred数组作为数据点，输入直线图表，颜色为红色
plt.show()#显示图表
plt.figure(2)#创建图表Figure 2
plt.plot(loss_history)#绘制损失函数曲线
plt.xlabel("iteration")#显示横坐标轴的名称为iteration
plt.ylabel("loss")#显示横坐标轴的名称为loss
plt.show()#显示图表