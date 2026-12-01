import pandas as pd
data=pd.read_csv(r"C:\Users\HARIKA\Downloads\iris.csv")
print(data.head())

from sklearn.cluster import KMeans
model=KMeans(n_clusters=3)

model.fit(data)
x=model.predict(data)

data['prediction']=x
data.to_csv(r"C:\Users\HARIKA\Downloads\iris_output.csv")
