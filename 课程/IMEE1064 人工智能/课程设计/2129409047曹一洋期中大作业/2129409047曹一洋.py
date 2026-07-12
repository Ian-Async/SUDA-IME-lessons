import csv
import numpy as np
import matplotlib.pyplot as plt

def gradDescent(X, y):
    N = X.shape[0]
    lr = 0.05
    beta = np.ones((1, 5))
    z = X.dot(beta.T)
    loss_history = np.zeros(1500)
    for i in range(1500):
        p1 = np.exp(z) / (1 + np.exp(z))
        first_order = -np.sum(X * (y - p1), 0, keepdims=True)
        beta -= first_order * lr
        z = X.dot(beta.T)
        l = np.sum(-y * z + np.log(1 + np.exp(z)))
        loss_history[i] = l

    print('iters: ', i+1)
    print('Gradient Descent Loss Function =',l)
    print('Gradient Descent Beta =',beta)

    return beta

if __name__ == "__main__":
    filename = "./penguins.csv"
    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)
        datax = []
        datay = []
        data_sex = []
        data_species = []
        for row in reader:
            datax.append([float(row[3]), float(row[4]), float(row[5]), float(row[6]), float(1.0)])
            datay.append([row[1]])
            data_sex.append([row[7]])
            data_species.append([row[1]])

    row_1 = []
    row_2 = []
    row_3 = []
    row_4 = []
    for element in datax:
        row_1.append(element[0])
        row_2.append(element[1])
        row_3.append(element[2])
        row_4.append(element[3])

    row_1_u = np.mean(row_1)
    row_2_u = np.mean(row_2)
    row_3_u = np.mean(row_3)
    row_4_u = np.mean(row_4)
    row_1_s = np.std(row_1,ddof = 1)
    row_2_s = np.std(row_2,ddof = 1)
    row_3_s = np.std(row_3,ddof = 1)
    row_4_s = np.std(row_4,ddof = 1)

    for element in datax:
        element[0] = (element[0] - row_1_u) / row_1_s
        element[1] = (element[1] - row_2_u) / row_2_s
        element[2] = (element[2] - row_3_u) / row_3_s
        element[3] = (element[3] - row_4_u) / row_4_s

    print("均值归一化后的数据集： \n", np.array(datax))


datax_1 = datax[:219]
datay_1 = datay[:219]
male_index = []
female_index = []
na_index = []
data_sex_1 = data_sex[:219]


for index in range(len(data_sex_1)):
    if data_sex_1[index] == ['MALE']:
        male_index.append(index)
    if data_sex_1[index] == ['FEMALE']:
        female_index.append(index)
    if data_sex_1[index] == ['NA']:
        na_index.append(index)
train_male_index = male_index[:int(len(male_index) * 0.8)]
train_female_index = female_index[:int(len(female_index) * 0.8)]
train_na_index = na_index[:int(len(female_index) * 0.8)]
train_set_A_C = []
for index in train_male_index + train_female_index + train_na_index:
    train_set_A_C.append(datax_1[index])
train_set_A_C = np.array(train_set_A_C)

datay_1_train = []
for i in train_male_index + train_female_index + na_index:
    if datay_1[i] == ['Adelie']:
        datay_1_train.append([0])
    if datay_1[i] == ['Chinstrap']:
        datay_1_train.append([1])

datay_1_train = np.array(datay_1_train)

X1 = np.array(train_set_A_C)
y1 = np.array(datay_1_train)

beta_1 = gradDescent(X1,y1)

print('训练出的企鹅Adelie和Chinstrap的分类器参数beta_1为：\n', beta_1)


datax_1 = datax[:219]
datay_1 = datay[:219]
male_index = []
female_index = []
na_index = []
data_sex_1 = data_sex[:219]
for index in range(len(data_sex_1)):
    if data_sex_1[index] == ['MALE']:
        male_index.append(index)
    if data_sex_1[index] == ['FEMALE']:
        female_index.append(index)
    if data_sex_1[index] == ['NA']:
        na_index.append(index)
test_male_index = male_index[int(len(male_index) * 0.8):]
test_female_index = female_index[int(len(female_index) * 0.8):]
test_na_index = na_index[int(len(female_index) * 0.8):]
test_set_A_C = []
for index in test_male_index + test_female_index + test_na_index:
    test_set_A_C.append(datax_1[index])
datay_1_train = []
for i in test_male_index + test_female_index + test_na_index:
    if datay_1[i] == ['Adelie']:
        datay_1_train.append([0])
    if datay_1[i] == ['Chinstrap']:
        datay_1_train.append([1])
datay_1_train = np.array(datay_1_train)
test_set_A_C = np.array(test_set_A_C)
z = test_set_A_C.dot(beta_1.T)
y_grad = 1 / (1 + np.exp(-z))
y_grad[y_grad < 0.5] = 0
y_grad[y_grad >= 0.5] = 1
error_grad = np.sum(np.abs(y_grad - datay_1_train)) / len(datay_1_train)

print("分类器在测试集上的错误率: %.4f" % error_grad)

datax_2 = datax[:151] + datax[219:]
datay_2 = datay[:151] + datay[219:]
male_index = []
female_index = []
na_index = []
data_sex_2 = data_sex[:151] + data_sex[219:]
for index in range(len(data_sex_2)):
    if data_sex_2[index] == ['MALE']:
        male_index.append(index)
    if data_sex_2[index] == ['FEMALE']:
        female_index.append(index)
    if data_sex_2[index] == ['NA']:
        na_index.append(index)
train_male_index = male_index[:int(len(male_index) * 0.8)]
train_female_index = female_index[:int(len(female_index) * 0.8)]
train_na_index = na_index[:int(len(female_index) * 0.8)]
train_set_A_G = []
for index in train_male_index + train_female_index + train_na_index:
    train_set_A_G.append(datax_2[index])
train_set_A_G = np.array(train_set_A_G)
datay_2_train = []
for i in train_male_index + train_female_index + train_na_index:
    if datay_2[i] == ['Adelie']:
        datay_2_train.append([0])
    if datay_2[i] == ['Gentoo']:
        datay_2_train.append([1])
datay_2_train = np.array(datay_2_train)

X2 = np.array(train_set_A_G)
y2 = np.array(datay_2_train)
beta_2 = gradDescent(X2,y2)
beta_2_train = beta_2
print('训练出的企鹅Adelie和Chinstrap的分类器参数beta_2_train为：\n', beta_2_train)


datax_2 = datax[:151] + datax[219:]
datay_2 = datay[:151] + datay[219:]
male_index = []
female_index = []
na_index = []
data_sex_2 = data_sex[:151] + data_sex[219:]
for index in range(len(data_sex_2)):
    if data_sex_2[index] == ['MALE']:
        male_index.append(index)
    if data_sex_2[index] == ['FEMALE']:
        female_index.append(index)
    if data_sex_2[index] == ['NA']:
        na_index.append(index)
test_male_index = male_index[int(len(male_index) * 0.8):]
test_female_index = female_index[int(len(female_index) * 0.8):]
test_na_index = na_index[int(len(female_index) * 0.8):]
test_set_A_G = []
for index in test_male_index + test_female_index + test_na_index:
    test_set_A_G.append(datax_2[index])
datay_2_train = []
for i in test_male_index + test_female_index + test_na_index:
    if datay_2[i] == ['Adelie']:
        datay_2_train.append([0])
    if datay_2[i] == ['Gentoo']:
        datay_2_train.append([1])
datay_2_train = np.array(datay_2_train)
test_set_A_G = np.array(test_set_A_G)
z = test_set_A_G.dot(beta_2.T)
y_grad = 1 / (1 + np.exp(-z))
y_grad[y_grad < 0.5] = 0
y_grad[y_grad >= 0.5] = 1
error_grad = np.sum(np.abs(y_grad - datay_2_train)) / len(datay_2_train)

print("分类器在测试集上的错误率: %.4f" % error_grad)

datax_3 = datax[151:]
datay_3 = datay[151:]
male_index = []
female_index = []
na_index = []
data_sex_3 = data_sex[151:]
for index in range(len(data_sex_3)):
    if data_sex_3[index] == ['MALE']:
        male_index.append(index)
    if data_sex_3[index] == ['FEMALE']:
        female_index.append(index)
    if data_sex_3[index] == ['NA']:
        na_index.append(index)
train_male_index = male_index[:int(len(male_index) * 0.8)]
train_female_index = female_index[:int(len(female_index) * 0.8)]
train_na_index = na_index[:int(len(female_index) * 0.8)]
train_set_C_G = []
for index in train_male_index + train_female_index + train_na_index:
    train_set_C_G.append(datax_3[index])
train_set_C_G = np.array(train_set_C_G)
datay_3_train = []
for i in train_male_index + train_female_index + train_na_index:
    if datay_3[i] == ['Chinstrap']:
        datay_3_train.append([0])
    if datay_3[i] == ['Gentoo']:
        datay_3_train.append([1])
datay_3_train = np.array(datay_3_train)

N = train_set_C_G.shape[0]
lr = 0.05
beta = np.ones((1, 5))
z = train_set_C_G.dot(beta.T)
loss_history = np.zeros(1500)
for i in range(1500):
    p1 = np.exp(z) / (1 + np.exp(z))
    first_order = -np.sum(train_set_C_G * (datay_3_train - p1), 0, keepdims=True)
    beta -= first_order * lr
    l = np.sum(-datay_3_train * z + np.log(1 + np.exp(z)))
    z = train_set_C_G.dot(beta.T)
    loss_history[i] = l
print('迭代次数: ', i + 1)
print('损失函数值 =', l)
print('训练出的参数值 =', beta)
beta_3_train = beta

print('训练出的企鹅Adelie和Chinstrap的分类器参数beta_3_train为：\n', beta_3_train)
beta_3 = beta_3_train

datax_3 = datax[151:]
datay_3 = datay[151:]
male_index = []
female_index = []
na_index = []
data_sex_3 = data_sex[151:]
for index in range(len(data_sex_3)):
    if data_sex_3[index] == ['MALE']:
        male_index.append(index)
    if data_sex_3[index] == ['FEMALE']:
        female_index.append(index)
    if data_sex_3[index] == ['NA']:
        na_index.append(index)
test_male_index = male_index[int(len(male_index) * 0.8):]
test_female_index = female_index[int(len(female_index) * 0.8):]
test_na_index = na_index[int(len(female_index) * 0.8):]
test_set_C_G = []
for index in test_male_index + test_female_index + test_na_index:
    test_set_C_G.append(datax_3[index])
datay_3_train = []
for i in test_male_index + test_female_index + test_na_index:
    if datay_3[i] == ['Chinstrap']:
        datay_3_train.append([0])
    if datay_3[i] == ['Gentoo']:
        datay_3_train.append([1])
datay_3_train = np.array(datay_3_train)
test_set_C_G = np.array(test_set_C_G)
z = test_set_C_G.dot(beta_3.T)
y_grad = 1 / (1 + np.exp(-z))
y_grad[y_grad < 0.5] = 0
y_grad[y_grad >= 0.5] = 1
error_grad = np.sum(np.abs(y_grad - datay_3_train)) / len(datay_3_train)

print("分类器在测试集上的错误率: %.4f" % error_grad)

# 多分类筛选验证
def test_all_classification():
    datax_test = []
    datay_test = []
    male_index = []
    female_index = []
    na_index = []
    for index in range(151):
        if data_sex[index] == ['MALE']:
            male_index.append(index)
        if data_sex[index] == ['FEMALE']:
            female_index.append(index)
        if data_sex[index] == ['NA']:
            na_index.append(index)
    for index in male_index[int(len(male_index) * 0.8):]:
        datax_test.append(datax[index])
        datay_test.append(datay[index])
    for index in female_index[int(len(female_index) * 0.8):]:
        datax_test.append(datax[index])
        datay_test.append(datay[index])
    for index in na_index[int(len(na_index) * 0.8):]:
        datax_test.append(datax[index])
        datay_test.append(datay[index])

    male_index = []
    female_index = []
    na_index = []
    for index in range(151, 219):
        if data_sex[index] == ['MALE']:
            male_index.append(index)
        if data_sex[index] == ['FEMALE']:
            female_index.append(index)
        if data_sex[index] == ['NA']:
            na_index.append(index)
    for index in male_index[int(len(male_index) * 0.8):]:
        datax_test.append(datax[index])
        datay_test.append(datay[index])
    for index in female_index[int(len(female_index) * 0.8):]:
        datax_test.append(datax[index])
        datay_test.append(datay[index])
    for index in na_index[int(len(na_index) * 0.8):]:
        datax_test.append(datax[index])
        datay_test.append(datay[index])

    male_index = []
    female_index = []
    na_index = []
    for index in range(219, 342):
        if data_sex[index] == ['MALE']:
            male_index.append(index)
        if data_sex[index] == ['FEMALE']:
            female_index.append(index)
        if data_sex[index] == ['NA']:
            na_index.append(index)
    for index in male_index[int(len(male_index) * 0.8):]:
        datax_test.append(datax[index])
        datay_test.append(datay[index])
    for index in female_index[int(len(female_index) * 0.8):]:
        datax_test.append(datax[index])
        datay_test.append(datay[index])
    for index in na_index[int(len(na_index) * 0.8):]:
        datax_test.append(datax[index])
        datay_test.append(datay[index])
    print('测试集数据：\n', np.array(datax_test))
    print('测试集标签：\n', np.array(datay_test))
    datax_test = np.array(datax_test)
    y_pre_1 = 1 / (1 + np.exp(-datax_test.dot(beta_1.T)))
    y_pre_1[y_pre_1 < 0.5] = 0
    y_pre_1[y_pre_1 >= 0.5] = 1
    y_pre_1 = list(y_pre_1)
    for index in range(len(y_pre_1)):
        if y_pre_1[index] == 0:
            y_pre_1[index] = 'Adelie'
        if y_pre_1[index] == 1:
            y_pre_1[index] = 'Chinstrap'
    print('用beta_1测试后的结果：\n', y_pre_1)
    y_pre_2 = 1 / (1 + np.exp(-datax_test.dot(beta_2.T)))
    y_pre_2[y_pre_2 < 0.5] = 0
    y_pre_2[y_pre_2 >= 0.5] = 1
    y_pre_2 = list(y_pre_2)
    for index in range(len(y_pre_2)):
        if y_pre_2[index] == 0:
            y_pre_2[index] = 'Adelie'
        if y_pre_2[index] == 1:
            y_pre_2[index] = 'Gentoo'
    print('用beta_2测试后的结果：\n', y_pre_2)
    y_pre_3 = 1 / (1 + np.exp(-datax_test.dot(beta_3.T)))
    y_pre_3[y_pre_3 < 0.5] = 0
    y_pre_3[y_pre_3 >= 0.5] = 1
    y_pre_3 = list(y_pre_3)
    for index in range(len(y_pre_3)):
        if y_pre_3[index] == 0:
            y_pre_3[index] = 'Chinstrap'
        if y_pre_3[index] == 1:
            y_pre_3[index] = 'Gentoo'
    print('用beta_3测试后的结果：\n', y_pre_3)
    Adelie = np.zeros((1, len(datax_test)))
    Chinstrap = np.zeros((1, len(datax_test)))
    Gentoo = np.zeros((1, len(datax_test)))
    for index in range(len(datax_test)):
        if y_pre_1[index] == 'Adelie':
            Adelie[0, index] += 1
        if y_pre_2[index] == 'Adelie':
            Adelie[0, index] += 1
        if y_pre_3[index] == 'Adelie':
            Adelie[0, index] += 1
        if y_pre_1[index] == 'Chinstrap':
            Chinstrap[0, index] += 1
        if y_pre_2[index] == 'Chinstrap':
            Chinstrap[0, index] += 1
        if y_pre_3[index] == 'Chinstrap':
            Chinstrap[0, index] += 1
        if y_pre_1[index] == 'Gentoo':
            Gentoo[0, index] += 1
        if y_pre_2[index] == 'Gentoo':
            Gentoo[0, index] += 1
        if y_pre_3[index] == 'Gentoo':
            Gentoo[0, index] += 1
    print('Adelie得到的票数情况：\n', Adelie)
    print('Chinstrap得到的票数情况：\n', Chinstrap)
    print('Gentoo得到的票数情况：\n', Gentoo)
    y_pre = []
    y_no = 0
    for i in range(Adelie.shape[1]):
        if Adelie[0, i] >= 2:
            y_pre.append(['Adelie'])
        if Chinstrap[0, i] >= 2:
            y_pre.append(['Chinstrap'])
        if Gentoo[0, i] >= 2:
            y_pre.append(['Gentoo'])
        if Adelie[0, i] == Chinstrap[0, i] == Gentoo[0, i] == 1:
            y_no += 1
    print('三分类模型预测结果：\n', y_pre)
    error = 0
    for index in range(len(y_pre)):
        if y_pre[index] != datay_test[index]:
            error += 1
        if y_pre[index] == datay_test[index]:
            error += 0
    acc = 1 - error / (len(y_pre) - y_no)
    return acc


print('模型在测试集上的正确率： %.4f ' % test_all_classification())





