import pandas as pd
import matplotlib.pyplot as pit

df = pd.read_csv("StudentsPerformance.csv")
print(df.head())

mean_math = df["math score"].mean()
mean_read = df["reading score"].mean()
mean_write = df["writing score"].mean()

print(mean_write)
print(mean_math)
print(mean_read)