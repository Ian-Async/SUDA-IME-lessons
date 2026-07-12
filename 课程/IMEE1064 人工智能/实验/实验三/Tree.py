import csv
from sklearn.feature_extraction import DictVectorizer
from sklearn.preprocessing import LabelBinarizer
from sklearn import tree
import matplotlib.pyplot as plt
from matplotlib.pylab import style
style.use('ggplot')
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

def is_number(n):
    is_number = True
    try:
        num = float(n)
        # 检查 "nan"
        is_number = num == num   # 或者使用 `math.isnan(num)`
    except ValueError:
        is_number = False
    return is_number

def loadData(filename):
    with open(filename,'r',encoding='GBK') as f:
        reader = csv.reader(f)
        header_row = next(reader)
        featureList = []
        labelList = []
        for row in reader:
            labelList.append(row[len(row)-1])
            rowDict = {}
            for i in range(1,len(row)-2):
                if is_number(row[i]) == True:
                    rowDict[header_row[i]] = float(row[i])
                else:
                    rowDict[header_row[i]]=row[i]
            featureList.append(rowDict)
    print(featureList)
    print(labelList)
    return featureList,labelList

def createDTree(featureList,labelList):
    vec = DictVectorizer()
    dummyX = vec.fit_transform(featureList).toarray()
    print("dummyX:"+str(dummyX))
    print(vec.get_feature_names_out())

    lb = LabelBinarizer()
    dummyY = lb.fit_transform(labelList)
    print("dummyY: ",str(dummyY))

    clf = tree.DecisionTreeClassifier(criterion='gini')
    clf = clf.fit(dummyX,dummyY)
    print("clf: ",str(clf))
    print(vec.get_feature_names_out())
    return clf,vec.get_feature_names_out()

if __name__ == "__main__":
    # read data from csv file
    filename="./data/西瓜3.0.csv"
    featureList,labelList=loadData(filename)
    tree_new,features=createDTree(featureList,labelList)
    plt.figure()
    L1=tree.plot_tree(tree_new,feature_names=features,class_names=['不是好瓜', '是好瓜'])
    plt.show()

