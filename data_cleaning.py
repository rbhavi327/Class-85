import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('country_vaccinations.csv')
print("***************************************************** \n \n")
print('Original:')
print(df)

print("***************************************************** \n \n")
print('First 10 rows:')
print(df.head(10))
print("***************************************************** \n \n")
print('\n Rows with null values:')
print(df.isnull().any())
print("***************************************************** \n \n")
fig,ax=plt.subplots(figsize=(15,20))
sns.heatmap(df.isnull(),cbar=False,cmap='viridis',ax=ax)
plt.show()
clean_df = df.dropna()
print(clean_df)
clean_df = df.dropna(how='all')

clean_df = clean_df.fillna(method='bfill')

interpolate_df = clean_df.interpolate()

final_df = interpolate_df.dropna()
print("***************************************************** \n \n")
print(final_df)