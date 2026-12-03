import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset('penguins')
print("******************************************\n \n")
print('Original Dataset:')
print(df)

print("******************************************\n \n")
print('Null values:')
print(df.isnull().any())

#Visualise with heatmap
fig,ax=plt.subplots(figsize=(15,20))
sns.heatmap(df.isnull(),cbar=False,cmap='viridis',ax=ax)
plt.show()

#Remove completely empty rows
clean_df = df.dropna(how='any')

print("******************************************\n \n")
print('dataset without empty rows:')
print(clean_df)

interpolate_df = clean_df.interpolate()
print("******************************************\n \n")
print('dataset interpolated:')
print(interpolate_df)

no_null_df = clean_df.dropna()
print("******************************************\n \n")
print('Dataset with null values records removed:')
print(no_null_df)
