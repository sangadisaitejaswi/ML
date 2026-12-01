import pandas as pd
data=pd.read_csv(r"C:\Users\HARIKA\Downloads\diabetes (1).csv")


x=data.iloc[ :100 ,1 :].values
y=data.iloc[ :100 ,1].values
#print(x,type(x))

from sklearn.model_selection import train_test_split
xtrain,xtest,ytrain,ytest=train_test_split(x,y,test_size=0.2,random_state=2)


####svm
from sklearn.svm import SVC
modelsvm=SVC(kernel='poly')
modelsvm.fit(xtrain,ytrain)
ypredsvm=modelsvm.predict(xtest)


###KNN
from sklearn.neighbors import KNeighborsClassifier
modelknn=KNeighborsClassifier(n_neighbors=5)
modelknn.fit(xtrain,ytrain)
ypredknn=modelknn.predict(xtest)
###naive bayes
from sklearn.naive_bayes import GaussianNB
modelnb=GaussianNB()
modelnb.fit(xtrain,ytrain)
yprednb=modelnb.predict(xtest)
####decision tree
from sklearn.tree import DecisionTreeClassifier
modeldt=DecisionTreeClassifier(criterion='entropy')
modeldt.fit(xtrain,ytrain)
ypreddt=modeldt.predict(xtest)
###random forest
from sklearn.ensemble import RandomForestClassifier
modelrf=RandomForestClassifier(n_estimators=50)
modelrf.fit(xtrain,ytrain)
ypredrf=modelrf.predict(xtest)
####logistic regression
from sklearn.linear_model import LogisticRegression
modellr=LogisticRegression()
modellr.fit(xtrain,ytrain)
ypredlr=modellr.predict(xtest)


from sklearn.metrics import accuracy_score,precision_score,recall_score

print('svm accuracy',accuracy_score(ytest,ypredsvm)*100)
print('knn accuracy',accuracy_score(ytest,ypredknn)*100)
print('RF accuracy',accuracy_score(ytest,ypredrf)*100)
print('DT accuracy',accuracy_score(ytest,ypreddt)*100)
print('logistic accuracy',accuracy_score(ytest,ypredlr)*100)
print('Bayes accuracy',accuracy_score(ytest,yprednb)*100)
