import numpy as np
import matplotlib.pyplot as plt
X = np.array([np.ones(100),np.random.rand(100)])
y = np.dot([4, 3], X) + np.random.rand(100)
plt.scatter(X[1, :], y)
plt.figure(1)
plt.xlabel("x")
plt.ylabel("y")

print(X.shape)
print(y.shape)
print('gradient descent start')
alpha = 0.01
num_iter = 300
theta = np.random.randn(2)

loss_history = np.zeros(num_iter)
theta_history = np.zeros((num_iter, 2))
m = len(y)
for i in range(num_iter):
    idx = i%m
    X_sample = X[:,idx]
    y_pred = np.dot(theta, X_sample)
    theta = theta - alpha*np.dot((y_pred - y[idx]), X_sample.T)
    loss = 1/2 * np.sum(np.square(y_pred - y[idx]))
    theta_history[i, :] = theta
    loss_history[i] = loss
    if i%100 == 1:
        print('theta is',theta)
        print('current loss is',loss)

print(theta)
y_pred = np.dot(theta, X)
plt.plot(X[1, :], y_pred,color='r')
plt.show()
plt.figure(2)
plt.plot(loss_history)
plt.xlabel("iteration")
plt.ylabel("loss")
plt.show()

