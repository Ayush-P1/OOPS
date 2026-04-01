import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Sample data
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [24, 30, 22, 35, 29],
    'Salary': [70000, 80000, 60000, 90000, 65000],
    'Experience': [2, 5, 3, 10, 4]
}

# Create DataFrame
df = pd.DataFrame(data)

# Select only numeric columns for the heatmap
numeric_df = df.select_dtypes(include=['float64', 'int64'])

# Create the correlation matrix
corr_matrix = numeric_df.corr()

# Plot the heatmap
plt.figure(figsize=(8, 6))  # Set the size of the figure
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', linewidths=0.5)

# Add title
plt.title('Correlation Heatmap')

# Show the plot
plt.show()
