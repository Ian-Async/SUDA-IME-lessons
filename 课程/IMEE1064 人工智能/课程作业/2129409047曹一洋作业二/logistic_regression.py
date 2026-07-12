import csv#csv模块提供用户对csv文件进行读写操作
import numpy as np
import matplotlib.pyplot as plt#引用两个数据库


def newton(X, y):#定义牛顿法
    """
    Input:
        X: np.array with shape [N, 3]. Input.
        y: np.array with shape [N, 1]. Label.
    Return:
        beta: np.array with shape [1, 3]. Optimal params with newton method
    """
    N = X.shape[0]
    # initialization
    beta = np.ones((1, 3))
    # shape [N, 1]
    z = X.dot(beta.T)  # 定义一个中间量z
    # log-likehood
    old_l = 0
    new_l = np.sum(-y * z + np.log(1 + np.exp(z)))  # 目标函数
    iters = 0
    while (np.abs(old_l - new_l) > 1e-5):#计算𝑝_1=𝑒^𝑧/(1+𝑒^𝑧 )
        # shape [N, 1]
        p1 = np.exp(z) / (1 + np.exp(z))
        # shape [N, N]
        p = np.diag((p1 * (1 - p1)).reshape(N))#计算(𝜕ℓ(𝛽))/𝜕𝛽=−∑_(𝑖=1)^𝑚▒〖(𝑥_𝑖 ) ̂(𝑦_𝑖−𝑝_1)〗
        # shape [1, 3]
        first_order = -np.sum(X * (y - p1), 0, keepdims=True)  # 一阶求导
        # shape [3, 3]
        second_order = X.T.dot(p).dot(X)  # 二阶求导

        # update
        beta -= first_order.dot(np.linalg.inv(second_order))
        z = X.dot(beta.T)
        old_l = new_l
        new_l = np.sum(-y * z + np.log(1 + np.exp(z)))

        iters += 1
    print('iters: ', iters)#输出
    print('Newton Loss Function =',new_l)
    print('Newton Descent Beta =',beta)
    return beta

def gradDescent(X, y):
    """
    Input:
        X: np.array with shape [N, 3]. Input.
        y: np.array with shape [N, 1]. Label.
    Return:
        beta: np.array with shape [1, 3]. Optimal params with gradient descent method
    """

    N = X.shape[0]
    lr = 0.1  # 学习率,对结果影响很大
    # initialization
    beta = np.ones((1, 3))
    # shape [N, 1]
    z = X.dot(beta.T)

    for i in range(200):  # 迭代次数
        # shape [N, 1]
        p1 = np.exp(z) / (1 + np.exp(z))#计算𝑝_1=𝑒^𝑧/(1+𝑒^𝑧 )
        # shape [1, 3]
        first_order = -np.sum(X * (y - p1), 0, keepdims=True)#计算(𝜕ℓ(𝛽))/𝜕𝛽=−∑_(𝑖=1)^𝑚▒〖(𝑥_𝑖 ) ̂(𝑦_𝑖−𝑝_1)〗

        # update
        beta -= first_order * lr# 更新参数
        z = X.dot(beta.T)

    l = np.sum(-y * z + np.log(1 + np.exp(z)))  # 更新目标函数
    print('iters: ', i+1)
    print('Gradient Descent Loss Function =',l)
    print('Gradient Descent Beta =',beta)
    return beta


if __name__ == "__main__":
    # read data from csv file
    filename = "./data[表情]3.0.csv"#引入python文件的路径（相对路径），./表示之前路径相同（避免每个主机的主机名不同的问题）
    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)#next()返回迭代对象的下一个项目
        datax = []
        datay = []
        density = []
        sugar = []
        for row in reader:#逐行读取数据
            datax.append([float(row[7]), float(row[8]), float(1.0)])#最后一个是全1.0一列
            datay.append([float(row[10])])
            density.append(float(row[7]))
            sugar.append(float(row[8]))

 # 分别用newton法和梯度递降法求最优参数beta_1，beta_2
    X = np.array(datax)
    y = np.array(datay)
    beta_1 = newton(X, y)
    beta_2 = gradDescent(X, y)


    #在训练集数据上，画出真实标签、牛顿法和梯度下降法得到的预测结果
    plt.figure(1)#创造一个名为Figure 1的图表
    plt.subplot(311)#三行一列的列表的第一整行
    plt.plot(density[:8], sugar[:8], 'bo')#在density数组中获取到8的字符，在sugar数组中获取到8的字符，以蓝点输出
    plt.plot(density[8:], sugar[8:], 'r+')#在density数组中获取8以后的字符，在sugar数组中获取8以后的字符，以红色十字输出
    plt.title('Ground Truth')# 画出点、直线，以及文件标题
    y_newton = 1 / (1 + np.exp(-X.dot(beta_2.T)))
    plt.subplot(312)#总图表三行一列的列表的第二行整行
    plt.plot(X[y_newton[:, 0] < 0.5, 0], X[y_newton[:, 0] < 0.5, 1], 'r+')#如果牛顿法y与x的偏差小于0.5，以红色十字输出
    plt.plot(X[y_newton[:, 0] > 0.5, 0], X[y_newton[:, 0] > 0.5, 1], 'bo')#如果牛顿法y与x的偏差大于0.5，以蓝点输出
    plt.title('Newton')#输出标题
    y_grad = 1 / (1 + np.exp(-X.dot(beta_1.T)))#y与x的函数关系
    plt.subplot(313)#总图表三行一列的列表的第三行整行
    plt.plot(X[y_grad[:, 0] < 0.5, 0], X[y_grad[:, 0] < 0.5, 1], 'r+')#如果梯度下降法y与x的偏差小于0.5，以红色十字输出
    plt.plot(X[y_grad[:, 0] > 0.5, 0], X[y_grad[:, 0] > 0.5, 1], 'bo')#如果梯度下降法y与x的偏差大于0.5，以蓝点输出
    plt.title('Gradient Descent')#输出标题


    # 在训练集数据上，统计牛顿法和梯度下降法的错误率
    y_newton[y_newton<0.5]=0
    y_newton[y_newton>= 0.5] = 1#定义牛顿法下偏差小于0.5为0，大于0.5为1
    y_grad[y_grad < 0.5] = 0
    y_grad[y_grad >= 0.5] = 1#定义梯度下降法下偏差小于0.5为0，大于0.5为1
    error_newton= np.sum(np.abs(y_newton-y)) / len(y)
    error_grad = np.sum(np.abs(y_grad - y)) / len(y)#定义两者错误率为个数除以总数
    print("***** 1.Newton Error Rate: %.4f"% error_newton)
    print("***** 2.Gradient Descent Error Rate: %.4f"% error_grad)#输出两者错误率


    # 画出两种方法分别对应的对率曲面
    fig = plt.figure(2)#定义图表2
    ax = plt.axes(projection="3d")#创建3d图标
    a1 = np.arange(start=0.01, stop=0.8, step=0.01)#调用数据（0.01开始，0.8结束，步长0.01）
    a2 = np.arange(start=0.01, stop=0.7, step=0.01)
    A1,A2 = np.meshgrid(a1, a2)#每个数据点的平面坐标为a1，a2
    # 牛顿法
    z = A1*beta_1[0, 0]+A2*beta_1[0, 1]+beta_1[0, 2]#牛顿法下z坐标的计算
    B = 1/(1+np.exp(-z))#带入图表中
    ax.plot_surface(A1,A2, B, alpha=0.9, cstride=1, rstride=1, cmap='rainbow')#点以A1,A2,B值为坐标，纵，列，行的总宽度，颜色映射
    # 梯度下降法
    z = A1 * beta_2[0, 0] + A2 * beta_2[0, 1] + beta_2[0, 2]#梯度下降法下z坐标的计算
    B = 1 / (1 + np.exp(-z))#带入图表中
    ax.plot_surface(A1, A2, B, alpha=0.9, cstride=1, rstride=1, cmap='spring')#点以A1,A2,B值为坐标，纵，列，行的总宽度，颜色映射
    plt.xlabel('density')#x轴命名为
    plt.ylabel('sugar rate')#y轴命名为
    plt.show()#输出图表