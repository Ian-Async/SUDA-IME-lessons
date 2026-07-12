import csv
import numpy as np
import matplotlib.pyplot as plt


def newton(X, y):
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
    while (np.abs(old_l - new_l) > 1e-5):
        # shape [N, 1]
        p1 = np.exp(z) / (1 + np.exp(z))
        # shape [N, N]
        p = np.diag((p1 * (1 - p1)).reshape(N))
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
    print('iters: ', iters)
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
        p1 = np.exp(z) / (1 + np.exp(z))
        # shape [1, 3]
        first_order = -np.sum(X * (y - p1), 0, keepdims=True)

        # update
        beta -= first_order * lr
        z = X.dot(beta.T)

    l = np.sum(-y * z + np.log(1 + np.exp(z)))  # 目标函数
    print('iters: ', i+1)
    print('Gradient Descent Loss Function =',l)
    print('Gradient Descent Beta =',beta)
    return beta


if __name__ == "__main__":
    # read data from csv file
    filename = "./data/西瓜3.0.csv"
    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)
        datax = []
        datay = []
        density = []
        sugar = []
        for row in reader:
            datax.append([float(row[7]), float(row[8]), float(1.0)])
            datay.append([float(row[10])])
            density.append(float(row[7]))
            sugar.append(float(row[8]))


    # 分别用newton法和梯度递降法求最优参数beta_1，beta_2
    X = np.array(datax)
    y = np.array(datay)
    beta_1 = newton(X, y)
    beta_2 = gradDescent(X, y)


    #在训练集数据上，画出真实标签、牛顿法和梯度下降法得到的预测结果
    plt.figure(1)
    plt.subplot(311)
    plt.plot(density[:8], sugar[:8], 'bo')
    plt.plot(density[8:], sugar[8:], 'r+')
    plt.title('Ground Truth')
    y_newton = 1 / (1 + np.exp(-X.dot(beta_2.T)))
    plt.subplot(312)
    plt.plot(X[y_newton[:, 0] < 0.5, 0], X[y_newton[:, 0] < 0.5, 1], 'r+')
    plt.plot(X[y_newton[:, 0] > 0.5, 0], X[y_newton[:, 0] > 0.5, 1], 'bo')
    plt.title('Newton')
    y_grad = 1 / (1 + np.exp(-X.dot(beta_1.T)))
    plt.subplot(313)
    plt.plot(X[y_grad[:, 0] < 0.5, 0], X[y_grad[:, 0] < 0.5, 1], 'r+')
    plt.plot(X[y_grad[:, 0] > 0.5, 0], X[y_grad[:, 0] > 0.5, 1], 'bo')
    plt.title('Gradient Descent')


    # 在训练集数据上，统计牛顿法和梯度下降法的错误率
    y_newton[y_newton<0.5]=0
    y_newton[y_newton>= 0.5] = 1
    y_grad[y_grad < 0.5] = 0
    y_grad[y_grad >= 0.5] = 1
    error_newton= np.sum(np.abs(y_newton-y)) / len(y)
    error_grad = np.sum(np.abs(y_grad - y)) / len(y)
    print("***** 1.Newton Error Rate: %.4f"% error_newton)
    print("***** 2.Gradient Descent Error Rate: %.4f"% error_grad)


    # 画出两种方法分别对应的对率曲面
    fig = plt.figure(2)
    ax = plt.axes(projection="3d")
    a1 = np.arange(start=0.01, stop=0.8, step=0.01)
    a2 = np.arange(start=0.01, stop=0.7, step=0.01)
    A1,A2 = np.meshgrid(a1, a2)
    # 牛顿法
    z = A1*beta_1[0, 0]+A2*beta_1[0, 1]+beta_1[0, 2]
    B = 1/(1+np.exp(-z))
    ax.plot_surface(A1,A2, B, alpha=0.9, cstride=1, rstride=1, cmap='rainbow')
    # 梯度下降法
    z = A1 * beta_2[0, 0] + A2 * beta_2[0, 1] + beta_2[0, 2]
    B = 1 / (1 + np.exp(-z))
    ax.plot_surface(A1, A2, B, alpha=0.9, cstride=1, rstride=1, cmap='spring')
    plt.xlabel('density')
    plt.ylabel('sugar rate')
    plt.show()








