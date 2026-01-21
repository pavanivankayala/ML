#Display the top 10 and bottom 10 rows and the total number of rows and columns.  
import pandas as pd
df = pd.read_csv("train.csv")
print(df.head(10))
print(df.tail(10))
print("Rows, Columns:", df.shape)
