import numpy as np
import matplotlib.pyplot as plt
X = np.array([np.ones(100),np.random.rand(100)])
y = np.dot([4, 3], X) + np.random.rand(100)
plt.figure(1)
plt.subplot(211)
plt.scatter(X[1, :], y,color='g')
#plt.show()
print(X.shape)
print(y.shape)
print('gradient descent start')
alpha = 0.01
num_iter = 1000
theta = np.random.randn(2)

loss_history = np.zeros(num_iter)
theta_history = np.zeros((num_iter, 2))
m = len(y)
for i in range(num_iter):
    y_pred = np.dot(theta, X)
    theta = theta - alpha/m*np.dot((y_pred - y), X.T)
    loss = 1/(2*m) * np.sum(np.square(y_pred - y))
    theta_history[i, :] = theta
    loss_history[i] = loss
    if i%100 == 1:
        print('theta is',theta)
        print('current loss is',loss)

print(theta)
y_pred = np.dot(theta, X)
plt.plot(X[1, :], y_pred,color='r')
plt.xlabel("x")
plt.ylabel("y")
#plt.show()
plt.subplot(212)
plt.plot(loss_history)
plt.xlabel("iteration")
plt.ylabel("loss")
plt.show()

