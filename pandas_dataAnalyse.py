import pandas as pd
from pandas._libs.lib import to_object_array_tuples

# 1. Business Understanding
# 2. Data Understanding
# 3. Data Preparation - Cleaning, Transformation, Feature Engineering
# 4. Data Modeling
# 5. Evaluation
# 6. Deployment

order_Details = pd.read_csv(filepath_or_buffer='data.txt')
# print(data.head())

# order_Details = pd.read_table(filepath_or_buffer='data.txt', sep= ",")

# print(order_Details.head())

### 1. perform initial analysis on the data

#Function - ()
#Attributes - (dataframe) - Instance of the class pandas.DataFrame

shape = order_Details.shape
# print(shape) #Attributes - (tuple) - Returns a tuple representing the dimensionality of the DataFrame.

### Terminology Alert

# * Rows - Observations/Records
# * Columns - Features/Variables/Parameters

isnull = order_Details.isnull().sum() #Attributes - (Series) - Returns the number of missing values in each column.
# print(isnull)                         #chain of functions - call multiple functions in a single line of code

describe = order_Details.describe(include='all') #Function - () - Generates descriptive statistics that summarize the central tendency, dispersion and shape of a dataset’s distribution, excluding NaN values.
# print(describe)

dtypes = order_Details.dtypes #Attributes - (Series) - Returns the dtypes in the DataFrame.
# print(dtypes)

## 1.2 Find out the items sold in the restaurant
# order_Details.nunique() #Function - () - Returns the number of unique values in each column.
items_sold = order_Details['item_name'].unique() #Function - () - Returns the unique values in the specified column.
# print(items_sold)

##1.3 find out top 5 items sold in the restaurant
top_5_items = order_Details['item_name'].value_counts().head(5) #Function - () - Returns a Series containing counts of unique values. 
# The resulting object will be in descending order so that the first element is the most frequently-occurring element. Excludes NA values by default.
# print(top_5_items)

# top_5_items_by_quantity = order_Details.groupby('item_name')['quantity'].sum().sort_values(ascending=False).head(5) #Function - () - Groups the DataFrame using a mapper or by a Series of columns. Returns a DataFrameGroupBy object.
# print(top_5_items_by_quantity)

### 2. Data Cleaning
order_Details['item_price'] = order_Details['item_price'].str.replace(pat='$', repl='').astype(float) #Function - () - Converts the data type of the specified column to float.

# print(order_Details.head())
# print(order_Details.dtypes)
# print(order_Details.describe(include='all'))

total_sales = order_Details['item_price'].sum() #Function - () - Returns the sum of the values for the requested axis.
# print(total_sales)

# top_5_sales = order_Details.groupby('item_name')['item_price'].sum().sort_values(ascending=False).head(2)
# print(top_5_sales)
# print(top_5_sales.sum())

### 3. Pandas Data Structure

# 1. Series - 1D labeled array capable of holding any data type (integers, strings, floating point numbers, Python objects, etc.). The axis labels are collectively referred to as the index.
# 2. Dataframe - 2D Rows and Columns

series = pd.Series(data=(1,2,3.5,30.00))
# print(series)

student_marks = { "Names": ["John", "Alice", "Bob"],
                 "Math": [90, 80, 70],
                 "Science": [85, 75, 65],
                 "English": [80, 70, 60] } 
df = pd.DataFrame(data=student_marks)
# print(df)

## Filtering & Selecting & Sorting

import pandas as pd

euro_2012_data = pd.read_csv("Euro_2012_stats_TEAM.csv")

# 1. Filter the columns
filtered_euro_data = euro_2012_data[["Team", "Goals", "Yellow Cards", "Red Cards"]]
# print(type(filtered_euro_data))

# 2. FIX: Assign the sorted result back to a variable (or use inplace=True)
# sorted_euro_data = filtered_euro_data.sort_values(by="Yellow Cards", ascending=False).head()

# print(sorted_euro_data)

#list the teams got redcards
red_Cards_team = filtered_euro_data[filtered_euro_data["Red Cards"] == 1]
# print(red_Cards_team)

#list the teams more than 8 cards
yellow_card_teams = filtered_euro_data[filtered_euro_data["Yellow Cards"] >= 8]
# print(yellow_card_teams)

# 5. How to deal with missing values

employee_data = pd.read_csv("employee_data.csv")
# print(employee_data)

# 1. Remove Duplicate Records
employee_data.drop_duplicates(inplace=True) #inplace - the complete operations will impact original dataset
# print(employee_data)

# 2. Find out Null Entries
# print(employee_data.isnull().sum())
# print("Remove Null Entries")
# print(employee_data.dropna(inplace=True))
# print(employee_data.shape)

# 3. Record in a Document
# Client gave totally 7 observations out of which 3 entries are removed because dont have complete information

# 4. Get Approval
# send this to client and get the approval to proceed for Model Building or Model Training
# print(employee_data.isnull().sum())

## Level 2 of Data Cleaning

employee_added_details = pd.read_csv("employee_Data_s2.csv")
# print(employee_added_details.drop_duplicates(inplace=True))
# print(employee_added_details.isna().sum())
# print(employee_added_details[employee_added_details["Department"] == "Engineering"])

#1. Impute the relevant values in the salary column whnever it is NaN, based on Department Filtering

print(employee_added_details.drop_duplicates(inplace=True))
Nan_eng_Emp = employee_added_details[(employee_added_details["Department"] == "Engineering") & (employee_added_details["Salary"].isna())]

eng_employees = employee_added_details[(employee_added_details["Department"] == "Engineering")]
avg_salary_eng = eng_employees["Salary"].mean()

# 3. FIX: Target and update the missing values directly in the original DataFrame
# This finds rows where Dept is Engineering AND Salary is NaN, then targets the 'Salary' column
is_missing_eng_salary = (employee_added_details["Department"] == "Engineering") & (employee_added_details["Salary"].isna())
employee_added_details.loc[is_missing_eng_salary, "Salary"] = avg_salary_eng

print(employee_added_details[(employee_added_details["Department"] == "Engineering")])
