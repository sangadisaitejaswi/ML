import pandas as pd
data=pd.read_csv(r"C:\Users\HARIKA\Downloads\iris.csv")
##print(data)
##print(data.head())
##print(data.info())
##print(data.columns)

##spliting into independent and target features

x=data.iloc[:,:-1]
y=data.iloc[:,-1]

##spliting data into xtrain,xtest,ytrain,ytest
from sklearn.model_selection import train_test_split
xtrain,xtest,ytrain,ytest=train_test_split(x,y,test_size=0.2,random_state=5)

##model building
from sklearn.neighbors import KNeighborsClassifier
model=KNeighborsClassifier(n_neighbors=2)
model.fit(xtrain,ytrain)
ypred=model.predict(xtest)

##predicting accuracy
from sklearn.metrics import accuracy_score
print(accuracy_score(ytest,ypred)*100)

##feature prediction
print(model.predict([[1.2,2.3,4.2,0.8]]))


