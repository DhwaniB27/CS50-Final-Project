import sqlite3
import pandas as pd

df = pd.read_csv('Linreg/housing.csv')

con = sqlite3.connect('Linreg/housing.db')

df.to_sql('boston',con, if_exists='replace',index=False)

con.close()