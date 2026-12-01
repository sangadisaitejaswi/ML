import pandas as pd
data = pd.read_csv(r"D:\mlfilehandling\public-covid-19-cases-canada.csv")
##data.head()
##print(df.head())
##print("Rows and Columns:", df.shape)
##print(df.columns)
##print(df.isnull().sum())
##for col in df.columns:
##    print("\n", col)
##    print(df[col].unique())

##print(df.describe(include="all"))
##1(b)1
##df.replace(
##    ["NULL", "Not Reported", "Unknown", "Not reported"],
##    pd.NA,
##    inplace=True
##)
##
##df.dropna(inplace=True)
##def age_group(age):
##
##    try:
##        age = int(age)
##    except:
##        return None
##
##    if age <= 19:
##        return "0-19"
##    elif age <= 29:
##        return "20-29"
##    elif age <= 39:
##        return "30-39"
##    elif age <= 49:
##        return "40-49"
##    elif age <= 59:
##        return "50-59"
##    elif age <= 69:
##        return "60-69"
##    elif age <= 79:
##        return "70-79"
##    elif age <= 89:
##        return "80-89"
##    else:
##        return "90-99"
##
##df["age"] = df["age"].apply(age_group)
##print(df["age"].value_counts())
##df.to_csv("cleaned_covid_data.csv", index=False)
##
##print("Dataset saved successfully.")
#----------------------------Task-2-----------------
##d = {}
##
##for i in range(len(data)):
##
##    month = data.loc[i, 'date_report'][:7]
##    sex = data.loc[i, 'sex']
##
##    if sex == 'Male' or sex == 'Female':
##
##        if month not in d:
##            d[month] = {'Male': 0, 'Female': 0}
##
##        d[month][sex] += 1
##
##print(d)


##female = data[data['sex'] == 'Female']
##
##d = female['age'].value_counts()
##
##print(d)

##x = data[
##    (data['has_travel_history'] == 'f') &
##    (data['age'].isin(['50-59', '60-69', '70-79', '80-89', '90-99']))
##]
##
##x['date_report'] = x['date_report'].astype(str)
##
##x['month'] = x['date_report'].str[:7]
##
##print(x['month'].value_counts().head(2))
##
#---------------------------------Task3------------------------------------
##print(data.head())
##data['date_report'] = data['date_report'].astype(str)
##
##data['month'] = data['date_report'].str[:7]
##
##x = data[
##    (data['sex'] == 'Male') |
##    (data['sex'] == 'Female')
##]
##
##print(x.groupby(['month', 'sex']).size())

##x = data[data['sex'] == 'Female']
##
##print(x['age'].value_counts())

##x = data[
##    (data['has_travel_history'] == 'f') &
##    (data['age'].isin(['50-59', '60-69', '70-79', '80-89', '90-99']))
##]
##
##x['date_report'] = x['date_report'].astype(str)
##
##x['month'] = x['date_report'].str[:7]
##
##print(x['month'].value_counts().head(2))






















df.head()
