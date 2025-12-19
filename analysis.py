import pandas as pd
import re

df = pd.read_csv("data/Game_of_Thrones_Script.csv", sep=',')

df['Name'] = df['Name'].str.upper().str.split().str[0]

min_examples = 50
counts = df['Name'].value_counts()
print(counts.head(10))

keep = counts[counts > min_examples].head(5).index

filtered_df = df[df['Name'].isin(keep)]

filtered_df = filtered_df[filtered_df['Sentence'].str.split().str.len() >= 5]

filtered_df.to_csv('data/cleaned_data.csv', sep=',', index=False)