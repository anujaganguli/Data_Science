import pandas as pd

# function to read a csv file in pandas
df = pd.read_csv("data/data.csv")

# printing the string representation of the DataFrame
print("Printing entire DataFrame")
print()
print(df.to_string())
print()

# query for all rows in the data frame where calories is greater than 450
print("Printing rows where Calories > 450")
print()
print(df.query('Calories > 450'))
print()

# extracting rows where calories > 450 into a separate DataFrame
df_cal_grtr_450 = df.query('Calories > 450')
print(df_cal_grtr_450)

# sorting the new DataFrame by calories 

# ascending
print()
print(df_cal_grtr_450.sort_values(by="Calories"))

#desciencing
print()
print(df_cal_grtr_450.sort_values(by="Calories", ascending=False))

