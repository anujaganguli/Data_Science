import pandas as pd 
'''
creating data using a dictionary
there are 2 core objects in pandas: the DataFrame and the Series
DataFrame: a table 
'''

my_table = pd.DataFrame({"yes": [50,21], "no": [131,2]})
# showing the table data 
print(my_table)
print()

'''
creating data using a list of lists
there are 2 core objects in pandas: the DataFrame and the Series
DataFrame: a table 
'''
data = [["alice", 25, "new york"], ["charlie", 22, "paris"]]
my_table = pd.DataFrame(data,  columns = ["name","age","city"])
# showing the table data 
print(my_table)
print()

'''
creating data using a list of dictionaries
there are 2 core objects in pandas: the DataFrame and the Series
DataFrame: a table 
'''
data = [{"name": "alice", "age": 25, "city": "new york"}, {"name": "charlie", "age":22, "city":"paris"}]
my_table = pd.DataFrame(data)
# showing the table data 
print(my_table)
print()

'''
creating an empty DataFrame
'''
my_table = pd.DataFrame()
my_table["name"] =["alice", "charlie"]
my_table["age"] = [25,27]
print(my_table)
print()

'''
from the above data, pandas will infer the data types
'''
print(my_table.dtypes)