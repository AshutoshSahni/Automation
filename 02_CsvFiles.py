# csv files from website

import pandas as pd

#read csv file from the URL
df_premier21 = pd.read_csv('https://www.football-data.co.uk/mmz4281/2526/E2.csv')

# print(df_premier21.head())

# rename method
df_premier21.rename(columns={'FTHG': 'Home_Goals', 'FTAG': 'Away_Goals'}, inplace=True)

print(df_premier21.head())
