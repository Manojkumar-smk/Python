## Built-in Data Structures - To collect multiple data in a structure
## List - Ordered collection of items
## sets - Unordered collection of unique items
## Tuples - Ordered collection of items that cannot be changed
## Dictionary - key & value pairs 

# QUICK REFERENCE: PYTHON BUILT-IN DATA STRUCTURES
# +------------+----------+-----------+-----------+-----------------------------------+-----------------------------------------+
# | Structure  | Syntax   | Ordered?  | Mutable?  | Duplicates?                       | Main Use Case                           |
# +------------+----------+-----------+-----------+-----------------------------------+-----------------------------------------+
# | List       | [1, 2]   | Yes       | Yes       | Allowed                           | Storing a mutable sequence of items     |
# | Tuple      | (1, 2)   | Yes       | No        | Allowed                           | Fixed, immutable data; dictionary keys  |
# | Set        | {1, 2}   | No        | Yes       | Unique only                       | Eliminating duplicates; math operations |
# | Dictionary | {'a': 1} | Yes (3.7+)| Yes       | Keys unique; values duplicates ok | Fast lookups using key-value pairs      |
# +------------+----------+-----------+-----------+-----------------------------------+-----------------------------------------+

### 1. List________________________________________________________________________________________________________________
# List is a collection which is ordered and changeable. Allows duplicate members.
# 1. One Dimesional
# 2. Heterogenous (allow multiple data types)
# 3. Allow Duplicates
# 4. Mutable (can be changed)
# 5. Indexing and Slicing is allowed

student_marks = 90, 80, 70, 60, 50
# print(student_marks)
# print(type(student_marks))  # <class 'tuple'> "by default it is a tuple"


empty_cart =[]  # empty list
# print(type(empty_cart))  # <class 'list'>
items_to_buy = ['milk', 'bread', 'eggs', 'butter', "milk"] #can contain duplicates
# print(items_to_buy)   

#list can contain floats, strings, integers, booleans, and even other lists 
mixed_list = [1, 2.5, 'hello', True, [1, 2, 3]] #heterogeneous list
# print(mixed_list)
# print(len(mixed_list))  # 5
# print(mixed_list[2])  # hello              #indexing
# print(mixed_list[-3])  # hello
# print(mixed_list[0:2])  # [1, 2.5]
# print(mixed_list[2:5])  # ['hello', True, [1, 2, 3]]
# print(mixed_list[-3:-1])  # ['hello', True]

mixed_list[2] = 'world'  # changing the value at index 2
# print(mixed_list)  # [1, 2.5, 'world', True, [1, 2, 3]]    #mutable

mixed_list.append('new item')  # adding an item to the list
# print(mixed_list)  # [1, 2.5, 'world', True, [1, 2, 3], 'new item']

#### 2. Sets________________________________________________________________________________________________________________
# Set is a collection which is unordered and unindexed. No duplicate members.
# 1. Unordered
# 2. Heterogenous (allow multiple data types)
# 3. No Duplicates
# 4. Mutable (can be changed)
# 5. Indexing and Slicing is not allowed

#empty sets
empty_cart_2 = set()
type(empty_cart_2)  # <class 'set'>
items_to_buy_2 = {'milk', 'bread', 'eggs', 'butter', "milk"} #duplicates will be removed
# print(items_to_buy_2)  # {'milk', 'bread', 'eggs', 'butter'}  
mixed_set = {'milk', 'bread', 'eggs', 'butter', 1, 2.5, True} #heterogeneous set
# print(mixed_set)  # {1, 2.5, 'milk', 'bread', 'eggs', 'butter'}  # True is considered as 1 in set   
#integer, float, and boolean values are considered as duplicates in a set, so only one of them will be kept.

# items_to_buy_2[1] = 'cheese'  # TypeError: 'set' object is not subscriptable "Index not allowed in set"

items_to_buy_2.add('eggs')  # adding an item to the set

items_to_buy_2.remove('milk')  # removing an item from the set
# print(items_to_buy_2)  # {'bread', 'eggs', 'butter', 'cheese'}

items_to_buy_2.discard('milk')  # removing an item from the set, but no error if item not found

### 3. Tuples________________________________________________________________________________________________________________
# Tuple is a collection which is ordered and unchangeable. Allows duplicate members.    
# 1. Ordered
# 2. Heterogenous (allow multiple data types)
# 3. Allow Duplicates
# 4. Immutable (cannot be changed)
# 5. Indexing and Slicing is allowed

empty_cart_3 = ()  # empty tuple
# print(type(empty_cart_3))  # <class 'tuple'>

items_to_buy_3 = ('milk', 'bread', 1, 2.5, 'eggs', 'bread', 'butter')  #can contain duplicates
# print(items_to_buy_3)  #('milk', 'bread', 1, 2.5, 'eggs', 'bread', 'butter')

# items_to_buy_3[0] = 'cheese'  # TypeError: 'tuple' object does not support item assignment "Tuples are immutable"

# print(items_to_buy_3[0:3]) #ordered so indexing and slicing is allowed

count = items_to_buy_3.count('bread')  # 2  #counting the number of occurrences of an item in the tuple
# print(count)  # 2

index = items_to_buy_3.index('eggs')  # 4  #finding the index of an item in the tuple
# print(index)  # 4

### 4. Dictionary________________________________________________________________________________________________________________
# Dictionary is a collection which is unordered, changeable and indexed. No duplicate members.
# 1. Unordered
# 2. Heterogenous (allow multiple data types)
# 3. No Duplicates (keys must be unique)
# 4. Mutable (can be changed)
# 5. Indexing and Slicing is not allowed

empty_cart_4 = {}  # empty dictionary
# print(type(empty_cart_4))  # <class 'dict'>

items_to_buy_4 = {'milk': 1, 'bread': 2, 'eggs': 3, 'butter': 4}  #key-value pairs
# print(items_to_buy_4)  # {'milk': 1, 'bread': 2, 'eggs': 3, 'butter': 4}

items_to_buy_4 = { 'must_buy' :{'product_count' : 1, 'products': {'milk': {'Qty' : { 'value': 50, 'unit': 'kg' }}, 'price': { 'value': 2.5, 'unit': 'USD' }}}, 
                   'not_buy' : {'product_count' : 1, 'products':  {'bread': {'Qty': { 'value': 100, 'unit': 'kg'} }, 'price': { 'value': 3.0, 'unit': 'USD' }}}, 
                 }  #nested dictionary

# items_to_buy_4[0] = 'cheese'  # TypeError: 'dict' object is not subscriptable "Indexing not allowed in dictionary"
# print(items_to_buy_4['must_buy'].keys())
# print(items_to_buy_4.values())
items_to_buy_4['must_buy']['products']['milk']['price'] = 3.0  # changing the value of a nested dictionary
# print(items_to_buy_4['must_buy']['products']['milk'])  # {'product_count': 1, 'products': {'milk': {'Qty': 50, 'price': 3.0}, 'bread': {'Qty': 100, 'price': 3.0}, 'eggs': {'Qty': 12, 'price': 1.0}}}   


import pandas as pd

values = pd.DataFrame(items_to_buy_4['must_buy']['products']['milk']['Qty'].values())  # converting dictionary to dataframe
print(values)  #    Qty  price

student_marks = { "Names": ["John", "Alice", "Bob"],
                 "Math": [90, 80, 70],
                 "Science": [85, 75, 65],
                 "English": [80, 70, 60] }  # dictionary with lists as values

print(pd.DataFrame(student_marks))  # converting dictionary to dataframe
