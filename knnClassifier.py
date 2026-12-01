import pandas as pd
data=pd.read_csv(r"C:\Users\HARIKA\Downloads\iris.csv")
##print(data)
##print(data.head())
##print(data.info())
##print(data.columns)

##spliting into independent and target features

x=data.iloc[:,:-1].values
y=data.iloc[:,-1].values
print(x,type(x))

##spliting data into xtrain,xtest,ytrain,ytest
from sklearn.model_selection import train_test_split
xtrain,xtest,ytrain,ytest=train_test_split(x,y,test_size=0.2,random_state=2)

##model building for knn Classifier
from sklearn.neighbors import KNeighborsClassifier
model=KNeighborsClassifier(n_neighbors=2)
model.fit(xtrain,ytrain)
ypred=model.predict(xtest)




##predicting accuracy precision recall
from sklearn.metrics import accuracy_score,precision_score,recall_score
print(accuracy_score(ytest,ypred)*100)
print(precision_score(ytest,ypred,average='micro')*100)
print(recall_score(ytest,ypred,average='micro')*100)



##feature prediction
print(model.predict([[1.2,2.3,4.2,0.8]]))

##saving the model so that it can be used in any other
import pickle
pickle.dump(model,open('sample.pkl','wb'))




