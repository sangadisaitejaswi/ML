import pickle
saved_model=pickle.load(open('sample.pkl','rb'))

print(saved_model.predict([[6.2,3.3,1.2,1.8]]))
