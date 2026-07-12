import csv
import numpy as np
import matplotlib.pyplot as plt

if __name__ == "__main__":
    filename = "./data/西瓜3.0.csv"
    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)
        data = []
        for row in reader:
            data.append([float(row[7]), float(row[8]),float(row[10])])

data = np.array(data)
X0 = data[data[:,2]>0,:-1]
X1 = data[data[:,2]<1,:-1]
# 求正反例均值
miu0 = np.mean(X0, axis=0).reshape((-1, 1))
miu1 = np.mean(X1, axis=0).reshape((-1, 1))
# 求协方差
cov0 = np.cov(X0, rowvar=False)
cov1 = np.cov(X1, rowvar=False)
# 求出w
S_w = np.array(cov0 + cov1)
Omega = np.dot(np.linalg.inv(S_w),(miu0 - miu1))
# 画出点、直线
plt.figure(1)
plt.scatter(X0[:, 0], X0[:, 1], c='b', label='+', marker='+')
plt.scatter(X1[:, 0], X1[:, 1], c='r', label='-', marker='_')
#plt.plot([0, 1], [0, -Omega[0] / Omega[1]], label='y')
plt.xlabel('密度', fontproperties='SimHei', fontsize=15, color='green')
plt.ylabel('含糖率', fontproperties='SimHei', fontsize=15, color='green')
plt.title(r'LDA', fontproperties='SimHei', fontsize=25)
plt.legend(['POSITIVE', 'NEGATIVE'])
plt.show()

plt.figure(2)
map0=np.dot(X0,Omega)
map1=np.dot(X1,Omega)
fig = plt.figure(2)
ax = fig.add_subplot(projection='3d')
ax.scatter(X0[:, 0], X0[:, 1], map0,c='b',label='+')
ax.scatter(X1[:, 0], X1[:, 1], map1,c='r',label='-')
plt.legend()
plt.show()