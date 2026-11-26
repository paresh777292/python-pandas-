import pandas as pd

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Vikram', 'Neha'],
    'Marks': [78, 85, 92, 85, 67, 95],
    'Attendance': [80, 90, 95, 88, 70, 98]
}

df = pd.DataFrame(data)

print("Mean (Average):", df['Marks'].mean())
print("Median (Middle value):", df['Marks'].median())
print("Mode (Most frequent):", df['Marks'].mode()[0])

print("Minimum:", df['Marks'].min())
print("Maximum:", df['Marks'].max())
print("Range:", df['Marks'].max() - df['Marks'].min())
print("Variance:", df['Marks'].var())
print("Standard Deviation:", df['Marks'].std())

q1 = df['Marks'].quantile(0.25)
q3 = df['Marks'].quantile(0.75)
iqr = q3 - q1
print("25th Percentile (Q1):", q1)
print("75th Percentile (Q3):", q3)
print("IQR (Interquartile Range):", iqr)

print("\nComplete Statistical Summary:")
print(df.describe())

print("\nCorrelation between Marks & Attendance:")
print(df[['Marks', 'Attendance']].corr())
