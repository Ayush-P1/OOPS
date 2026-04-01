import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns 

df = pd.read_csv('/Users/ayush/Desktop/vs code/python/sample_data.csv')

print(df.head(100))
# print(df.info())
print(df.describe())
# print(df.isnull().sum())
# print("Duplicate rows:", df.duplicated().sum())
# print(df.index(3))
print(df[['Name', 'Age']])
"/n"
print("\nUsing loc to display 'Name' and 'Salary':")
print(df.loc[:, ['Name', 'Salary']])
# Apply describe to multiple columns, e.g., 'Age' and 'Salary'
print(df[['Age', 'Salary']].describe())
"/n"
plt.figure(figsize=(8,5))
sns.scatterplot(x='Age',y='Salary',data=df)
plt.title("Salary vs Age")
plt.show()
"/n"
plt.figure(figsize=(8,5))
sns.barplot(x='Name', y='Salary', data=df)
plt.title('Salary by Name')
plt.show()
"\n"
plt.figure(figsize=(8,5))
sns.lineplot(x='Name', y='Salary', data=df)
plt.title('Salary by Name')
plt.show()
"/n"
plt.figure(figsize=(8,5))
sns.boxplot(x='Name', y='Salary', data=df)
plt.title('Salary by Name')
plt.show()
"/n"
# df_matrix= df.corr
# plt.figure(figsize=(8,5))
# sns.heatmap(df_matrix,annot =True, cmap='coolwarm',linewidths=0.5)
# plt.title("correlation heatmap")
# plt.show()

dnum_f=df.select_dtypes(include=['float64','int64'])
corr= dnum_f.corr()
plt.figure(figsize=(8,5))
sns.heatmap( corr,annot=True,cmap='coolwarm',linewidths=0.5)
plt.title("heatmap correlation")
plt.show()



