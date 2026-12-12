#!/usr/bin/env python
# coding: utf-8

# # TASK #1: UNDERSTAND VARIABLES ASSIGNMENT

# In[6]:


# Define a variable named "x" and assign a number (integer) to it
# integer is a whole number (no decimals) that could be positive or negative

#this is my first code in python

x = 250


# In[4]:


# Let's view "x"
x


# In[7]:


# Define a variable named "y" and assign a number (float) to it
# Float are real numbers with a decimal point dividing the integer and fractional parts

y = 500.5


# In[8]:


# Let's view "y"
y


# In[9]:


# Let's overwrite "y" (assume your portfolio value increased)
y = 300.5


# In[10]:


# Notice that "y" will only contain the most recent value
y


# In[11]:


# Get the type of "x" which is integer
# integer is a whole number (no decimals) that could be positive or negative
type(x)


# In[12]:


# Get the type of "y" which is float
# Float are real numbers with a decimal point dividing the integer and fractional parts
type(y)


# MINI CHALLENGE #1:
# - We defined a variable x and we assigned these 4 values listed below to it. Without executing any code cells, what will these lines of code generate?
# - Verify your answer by executing the code cells
# 
# 
# 
# ```
# z = 1000
# z = 2000
# z = 5000
# z = 6000
# z
# ```
# 

# In[13]:


z = 1000
z = 2000
z = 5000
z = 6000
z


# # TASK #2: PERFORM MATH OPERATIONS IN PYTHON

# In[14]:


# Define a variable named i and initialize it with 20 
# Let's assume that we want to increment the value by 4 
i = 20
i = i + 4
i


# In[15]:


# Let's assume that you own a little grocery store 
# The price of 1 bottle of milk is $3 and we currently have 50 bottles
# We can calculate the total dollar value of our inventory as follows:
count = 50
price = 3
inventory = count * price
inventory


# In[16]:


# Let's assume you have $550 USD in our bank account
# We want to buy x number of IBM stocks using the total amount 
# each IBM stock is priced at $128 each

account_balance = 550
IBM_price = 128


# In[ ]:


# Divide the account balance by Amazon stock price and place the answer in units
units = account_balance/IBM_price
units


# MINI CHALLENGE #2:
# - Write a code that takes in APPLE (AAPL) stock prices at two days and calculate the return:
#   - AAPL price on day 1 = \$135
#   - AAPL price on day 2 = \$150
# 

# In[18]:


AAPL_price_1 = 135
AAPL_price_2 = 150
price_diff = AAPL_price_2 - AAPL_price_1
percentage_change = price_diff / AAPL_price_1 * 100
percentage_change


# # TASK #3: UNDERSTAND PRINT AND INPUT OPERATIONS

# In[19]:


# Print function is used to print elements on the screen
# Define a string x 
# A string in Python is a sequence of characters
# String in python are surrounded by single or double quotation marks
x = "Welcome to Rhyme's guided project in python"


# In[20]:


print(x)


# In[21]:


# Obtain the data type for 'x'
type(x)


# In[25]:


# The format() method formats the specified value and insert it in the placeholder
# The placeholder is defined using curly braces: {}
company_name = "Apple"
shares = 500

print("I own {} shares of {}" .format(shares, company_name))


# In[1]:


# input is a built-in function in python
# Obtain client data such as name, country and e-mail and print them all out on the screen

name = input('Welcome to the store, please enter your name:')
country = input('Enter your country:')
email = input('Enter your email:')


# In[2]:


name


# In[3]:


country


# In[5]:


print("My name is {}, I live in {}, and my e-mail is {}".format(name, country, email))


# MINI CHALLENGE #3:
# - Write a code that takes in the name of the stock, price at which it is selling, the number of stocks that you want to own and prints out the total funds required to buy this stock. Find a sample expected output below:
#   - Enter the price of the stock you want to buy: 3000  
#   - Enter the number of stocks that you want to buy: 5
#   - Enter the name of the stock that you want to buy: AMZN
#   - The total funds required to buy 5 number of AMZN stocks at 3000 is: 15000
# 

# In[1]:


x = input('Enter the price of the stock you want to buy:')
x = int(x)
y = input('Enter the number of stocks you want to buy:')
y = int(y)
z = input('Enter the name of the stock you want to buy:')

print('The total funds required to buy {} number of {} stocks at {} is {}' .format(y, z, x, x*y))


# # TASK #4: UNDERSTAND LISTS DATA TYPES

# In[2]:


# A list is a collection which is ordered and changeable. 
# List allows duplicate members.
grocery_list = ['oranges','apples','bananas']
grocery_list


# In[3]:


# Obtain the datatype
type(grocery_list)


# In[6]:


# Access specific elements in the list with Indexing
# Note that the first element in the list has an index of 0 (little confusing but you'll get used to it!)
grocery_list[2]


# MINI CHALLENGE #4:
# - Print the first, second and last element in the list below
# 
# ```
# grocery_list = ['milk', 'rice', 'eggs', 'bread', 'oranges', 'water']
# 
# ```
# 
# 

# In[14]:


grocery_list = ['milk', 'rice', 'eggs', 'bread', 'oranges', 'water']
grocery_list(0)


# # TASK #5: UNDERSTAND COMPARISON OPERATORS AND CONDITIONAL STATEMENTS

# In[ ]:


# Comparison Operator output could be "True" or "False"
# Let's cover equal '==' comparison operator first
# It's simply a question: "Is x equals y or not?"
# "True" output means condition is satisfied 
# "False" output means Condition is not satisfied (condition is not true) 


# In[ ]:


# Greater than or equal operator '>='



# In[ ]:


# Note that '==' is a comparison operator 
# Note that '=' is used for variable assignment (put 10 in x)


# In[ ]:





# - A simple if-else statement is written in Python as follows:
# 
# ```
# if condition:
#   statement #1
# else:
#   statement #2
# ```
# 
# - If the condition is true, execute the first indented statement
# - if the condition is not true, then execute the else indented statements. 
# - Note that Python uses indentation (whitespace) to indicate code sections and scope.

# In[ ]:


# Let's take an input from the user and grant or deny access accordingly


# In[ ]:





# MINI CHALLENGE #5:
# - Write a code that takes a number from the user and indicates if it's positive or negative

# # TASK #6: DEVELOP FUNCTIONS IN PYTHON

# In[ ]:


# Define a function that takes in two argument x and y and returns their multiplication 


# In[ ]:


# Call the function


# MINI CHALLENGE #6:
# - Write a code that takes in three inputs from the user and calculate their sum

# In[ ]:





# # TASK #7: UNDERSTAND FOR AND WHILE LOOPS

# In[ ]:


# List of strings


# In[ ]:





# In[ ]:


# Range() generates a list of numbers, which is used to iterate over with for loops.
# range() is 0-index based, meaning list indexes start at 0, not 1. 
# The last integer generated by range() is up to, but not including, last element. 
# Example: range(0, 7) generates integers from 0 up to, but not including, 7.


# In[ ]:


# While loop can be used to execute a set of statements as long as a certain condition holds true.


# MINI CHALLENGE #7:
# - Write a code that displays numbers from 1 to 10 using for and while loops
# 

# In[ ]:





# # TASK #8: CAPSTONE PROJECT

# Develop a guessing game that performs the following: 
# - The system will automatically generate a random number between 1 and 100. 
# - Users can insert any number between 1 and 100
# - The program shall be able to compare the number generated by the system and the number that has been entered by the user. The program shall print out one of the following options to help the user improve their next guess:
#     - You are right, great job!
#     - Your guess is low, try again!
#     - your guess is high, try again!
# 
# - The program exits when the user guess matches the number generated by the system
# 
# 

# In[8]:


import random

difficulty_ranges = {
    'easy': (1, 50),
    'medium': (1, 100),
    'hard': (1, 200),
}

while True:
    difficulty = input('Choose a difficulty (easy, medium, hard): ').strip().lower()
    if difficulty in difficulty_ranges:
        break
    print('Please choose easy, medium, or hard.')

min_number, max_number = difficulty_ranges[difficulty]
true_number = random.randint(min_number, max_number)
true_number


# In[9]:


guess_number = int(input('Enter you guess between {} and {}:'.format(min_number, max_number)))
guess_number


# In[10]:


while True:
    if guess_number == true_number:
        print('YOU ARE RIGHT GOOD JOB')
        break
        
    elif guess_number < true_number:
        print('YOUR GUESS IS LOW, PLEASE TRY AGAIN')
        guess_number = int(input('Enter your guess between {} and {}:'.format(min_number, max_number)))
        
    elif guess_number > true_number:
        print('YOUR GUESS IS HIGH, PLEASE TRY AGAIN')
        guess_number = int(input('Enter your guess between {} and {}:'.format(min_number, max_number)))
        


# In[ ]:





# In[ ]:





# # EXCELLENT JOB

# # MINI CHALLENGES SOLUTIONS

# MINI CHALLENGE #1 SOLUTION:
# - We defined a variable x and we assigned these 4 values listed below to it. Without executing any code cells, what will these lines of code generate?
# - Verify your answer by executing the code cells
# 
# ```
# z = 1000
# z = 2000
# z = 5000
# z = 6000
# z
# ```

# In[ ]:


# The output of this code is 5000
# Initially we put 1000 in z, then we overwrite it by placing 2000 in z, and then 5000 in z & finally 6000 in z
z = 1000
z = 2000
z = 5000
z = 6000
z


# MINI CHALLENGE #2 SOLUTION:
# - Write a code that takes in APPLE (AAPL) stock prices at two days and calculate the return:
#   - AAPL price on day 1 = \$135
#   - AAPL price on day 2 = \$150
# 

# In[ ]:


AAPL_price_1 = 135
AAPL_price_2 = 150

price_diff = AAPL_price_2 - AAPL_price_1
percentage_change = price_diff / AAPL_price_1 * 100

percentage_change


# MINI CHALLENGE #3 SOLUTION:
# - Write a code that takes in the name of the stock, price at which it is selling, the number of stocks that you want to own and prints out the total funds required to buy this stock. Find a sample expected output below:
#   - Enter the price of the stock you want to buy: 3000  
#   - Enter the number of stocks that you want to buy: 5
#   - Enter the name of the stock that you want to buy: AMZN
#   - The total funds required to buy 5 number of AMZN stocks at 3000 is: 15000

# In[ ]:


x = input("Enter the price of the stock you want to buy: ")
x = int(x)
y = input("Enter the number of stocks that you want to buy: ")
y = int(y)
z = input("Enter the name of the stock that you want to buy: ")
print('The total funds required to buy {} number of {} stocks at {} is {}'.format(y,z,x, x*y)) 


# MINI CHALLENGE #4 SOLUTION:
# - Print the first, second and last element in the list below
# 
# ```
# grocery_list = ['milk', 'rice', 'eggs', 'bread', 'oranges', 'water']
# 
# ```
# 

# In[ ]:


grocery_list = ['milk', 'rice', 'eggs', 'bread', 'oranges', 'water']
print(grocery_list[0])
print(grocery_list[1])
print(grocery_list[-1])


# MINI CHALLENGE #5 SOLUTION:
# - Write a code that takes a number from the user and indicates if it's positive or negative

# In[ ]:


x = int(input("Please enter an integer: "))

if x < 0:
    print('Number is Negative')
elif x > 0:
    print('Number is Positive')
else:    
    print ('Number is zero')


# MINI CHALLENGE #6 SOLUTION:
# - Write a code that takes in three inputs from the user and calculate their sum

# In[ ]:


def summation(x, y, z):
    return x + y + z


# In[ ]:


num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
num3 = int(input("Enter the third number: "))

total = summation(num1, num2, num3)

print('Total balance = {}'.format(total))


# MINI CHALLENGE #7 SOLUTION:
# - Write a code that displays numbers from 1 to 10 using for and while loops

# In[ ]:


i = 1
while (i < 11):
  print (i)
  i = i+1


# In[ ]:


for i in range(1, 11):
    print(i)


# In[ ]:




