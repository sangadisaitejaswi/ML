import pandas as pd
data=pd.read_csv(r"C:\Users\HARIKA\Downloads\forestfires.csv")

print(data.isnull().sum())
##data.fillna(1,inplace=True)
##print(data.isnull().sum())

from sklearn.preprocessing import LabelEncoder
le=LabelEncoder()
#print('before',data['month'])
data['month']=le.fit_transform(data['month'])
data['day']=le.fit_transform(data['day'])
#print('after',data['month'])
      
x=data.iloc[ : , :-1].values
y=data.iloc[ : ,-1].values

#print(x,type(x))

from sklearn.model_selection import train_test_split
xtrain,xtest,ytrain,ytest=train_test_split(x,y,test_size=0.3,random_state=72)

from sklearn.neighbors import KNeighborsRegressor
modelknn=KNeighborsRegressor(n_neighbors=3)
modelknn.fit(xtrain,ytrain)

ypredknn=modelknn.predict(xtest)

from sklearn.metrics import mean_squared_error
errorknn=mean_squared_error(ytest,ypredknn)
print('KNNError',errorknn**0.5)
