import pandas as pd

main_data = pd.read_csv('dataset/IMDB_processed_data.csv')

print('-' * 70)
print(main_data.head())
print('-' * 70)
print(main_data.shape)
print('-' * 19)
print(main_data.dtypes)
print('-' * 19)
print('-' * 13)
print(main_data.isnull().sum())
print('-' * 13)

print('-' * 54)
print(main_data.describe())
print('-' * 54)
print('-' * 16)
print(main_data['Rated'].value_counts())
print('-' * 25)