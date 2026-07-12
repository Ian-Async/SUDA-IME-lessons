#学习目标：使用DictVectorizer对使用字典存储的数据进行特征抽取和向量化
from sklearn.feature_extraction import DictVectorizer
#定义一组字典列表，用来表示多个数据样本（每个字典代表一个数据样本）
data_0 = [{'color':'black','sugar':0.133},{'color':'white','sugar':0.512},{'color':'green','sugar':0.978}]
data_1 = [{'color':'black','texture':'clear','sugar':0.133},{'color':'white','texture':'blur','sugar':0.512},{'color':'green','texture':'unclear','sugar':0.978}]
vec = DictVectorizer()
#输出转化后的特征矩阵
print(vec.fit_transform(data_0).toarray())
print(vec.fit_transform(data_1).toarray())
#输出各个维度的特征含义
print(vec.get_feature_names_out())
