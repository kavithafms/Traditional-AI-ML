# Step 1: Importing the libraries
import pandas as pd
from sklearn import linear_model

#step 2: Read the data from csv file

df = pd.read_csv(r'homeprices.csv')
print(df)

