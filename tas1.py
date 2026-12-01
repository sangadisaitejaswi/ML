import pandas as pd
##reading .csv file
data=pd.read_csv(r"C:\Users\HARIKA\Downloads\public-covid-19-cases-canada (1).csv")
##summarize
print(data.dtypes)
print(data.shape)
print(data.size)
print(data.info())
##column names
print(data.columns)
##for printing range of values(number data)
print(data.describe())
##printing useless values
print(data.isnull().sum())

print(data['sex'].unique())
print(data['age'].unique())
##removing NULL and Not Report
data=data[data['sex']!='Null']
data=data[data['age']!='Not Report']
##reformat age group
##converting age column to numeric
##data['age']=pd.to_numeric(data['age'],errors='coerce')
##removing NaN rows
data=data.dropna(subset=['age'])
def clean_age(age):
    age = str(age)

    if "<20" in age or "<18" in age:
        return "0-19"

    elif "20" in age:
        return "20-29"

    elif "30" in age:
        return "30-39"

    elif "40" in age:
        return "40-49"

    elif "50" in age:
        return "50-59"

    elif "60" in age:
        return "60-69"

    elif "70" in age:
        return "70-79"

    elif "80" in age:
        return "80-89"

    elif "90" in age:
        return "90-99"

    else:
        return "Unknown"

data['age'] = data['age'].apply(clean_age)

## checking
print(data['age'].dtype)
print(data['age'].value_counts())
##total number of infected persons
infected_count=data.groupby('age').size()
print(infected_count)







