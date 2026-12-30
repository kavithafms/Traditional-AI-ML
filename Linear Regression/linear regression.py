# step 1: Importing the libraries
import pandas as pd
from sklearn import linear_model
import warnings
warnings.filterwarnings("ignore")

# step 2: Read the data from csv file

df = pd.read_csv(r'homeprices.csv')
print(df)

# step 3: preprocessing the data i.e changin null values to median

df['bedroom'] = df ['bedroom'].fillna(df.bedroom.median())

print ("====>mean", df.bedroom.mean())
print ("===>median",df.bedroom.median())

# step 4: Identify the input and output columns i.e x and y

x=df[['area','bedroom','age']]
y=df['price']

# step 5: Identify the algorithm/model/brain

model=linear_model.LinearRegression()

# step 6: fit the date into algorithm/brain

model.fit(x,y)

# Step 7: Test your model with yours inputs

area = int(input("Enter the area in square feet "))
bedrooms = int(input("Enter the number of bedrooms "))
age = int(input("Enter the age of the house "))

res = model.predict([[area, bedrooms, age]])
print("Model output======>Price of the house",  res)

