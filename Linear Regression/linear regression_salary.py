# Step 1: Importing libraries

import pandas as pd
from sklearn import linear_model
import warnings
warnings.filterwarnings('ignore')

# step 2: Read the salary data CSV file

df = pd.read_csv(r'Salary_Data.csv')

print(df)

# Step 3: Preprocessing the data - Not required on this file since we dont have null or Nan values

# Step 4: identifying the inputs and outputs

x = df[['YearsExperience']] 
y = df['Salary']

# step 5: creating and training the model

model = linear_model.LinearRegression()

# step 6: Train the model

model.fit(x,y)

# step 7: Testing the model with user inputs

UserExperience = float(input("Enter the user experience "))

UserSalary = model.predict([[UserExperience]])

print("======> = ", UserSalary)

