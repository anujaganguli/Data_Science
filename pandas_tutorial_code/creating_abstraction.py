'''
 pandas does not have a show() method
 in this code, i will create my own show method
 '''

import pandas as pd

def show(df, rows):
    if rows is None:
        print(df.to_string())
    else:
        print(df.head(rows))



# function to read a csv file in pandas
df = pd.read_csv("data/data.csv")

print("Printing all rows:", show(df, None))

print("Printing 10 rows:", show(df, 10))

