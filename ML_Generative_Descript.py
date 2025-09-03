# -*- coding: utf-8 -*-


import pandas as pd

# Load the dataset
file_path = "D:/Border_Crossing_Entry_Data.csv"
data = pd.read_csv(file_path)

# Custom function to parse different date formats
def parse_date(date_str):
    formats = ['%m/%d/%Y', '%b %Y']
    for fmt in formats:
        try:
            return pd.to_datetime(date_str, format=fmt)
        except ValueError:
            pass
    return pd.NaT

# Apply the custom function to the 'Date' column
data['Date'] = data['Date'].apply(parse_date)
data = data.dropna(subset=['Date'])

# Extracting meaningful features from the date
data['Year'] = data['Date'].dt.year
data['Month'] = data['Date'].dt.month
data['Day'] = data['Date'].dt.day

# Convert 'Value' column to numeric, coercing errors to NaN
data['Value'] = pd.to_numeric(data['Value'], errors='coerce')

# Drop rows with NaN values in 'Value' column
data = data.dropna(subset=['Value'])

# One-hot encoding for categorical features
data = pd.get_dummies(data, columns=['Port Name', 'State', 'Measure'])

# Print column names to verify
print(data.columns)

print("About to create plot...")

#Generate Descriptive report
import matplotlib.pyplot as plt
import seaborn as sns

# Check column names before visualization
print(data.columns)

# Visualization for total crossings by year
plt.figure(figsize=(12, 7))
sns.lineplot(data=data, x='Year', y='Value')
plt.title('Total Border Crossings by Year', fontsize=16)
plt.xlabel('Year', fontsize=14)
plt.ylabel('Total Crossings', fontsize=14)
plt.grid(True)
plt.savefig("D:/ML_Generative_Description/Total_Crossings_by_Year_Customized.png")
plt.show()

# Visualization for total crossings by month
plt.figure(figsize=(12, 7))
sns.barplot(data=data, x='Month', y='Value')
plt.title('Total Border Crossings by Month', fontsize=16)
plt.xlabel('Month', fontsize=14)
plt.ylabel('Total Crossings', fontsize=14)
plt.grid(True)
plt.savefig("D:/ML_Generative_Description/Total_Crossings_by_Month_Customized.png")
plt.show()

print("Finished plot.")


# This code prints the column names to verify the presence of Measure.

