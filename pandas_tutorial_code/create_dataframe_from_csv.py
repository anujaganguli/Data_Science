import pandas as pd

# function to read a csv file in pandas
df = pd.read_csv("data/data.csv")

# printing the string representation of the DataFrame
print(df.to_string())

# printing the first 10 rows of the data
print(df.head(10))

# printing the last 10 rows of the data
print(df.tail(10))

# printing information about the data 
print(df.info())