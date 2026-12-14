import pandas as pd

# Dataset direct load - 1470 employees, 35 columns
url = "https://raw.githubusercontent.com/prernagoel/IBM-Employee-Attrition-Analysis-in-Python/master/WA_Fn-UseC_-HR-Employee-Attrition.csv"
df = pd.read_csv(url)

print("Shape:", df.shape)
print(df.head())
print(df.columns.tolist())
print(df['Attrition'].value_counts())

# 1. Attrition Rate
attrition_rate = (df['Attrition'] == 'Yes').mean() * 100
print(f"\nAttrition Rate: {attrition_rate:.1f}%")

# 2. Department wise Attrition
print("\n--- Department wise ---")
print(df.groupby('Department')['Attrition'].apply(lambda x: (x=='Yes').mean()*100).round(1))

# 3. OverTime ka effect
print("\n--- OverTime wise Attrition ---")
print(df.groupby('OverTime')['Attrition'].apply(lambda x: (x=='Yes').mean()*100).round(1))

# 4. Department + Count
print("\n--- Department Count ---")
print(df['Department'].value_counts())

# 5. MonthlyIncome - Chor ke jane walon ki salary kam hai?
print("\n--- Avg Monthly Income by Attrition ---")
print(df.groupby('Attrition')['MonthlyIncome'].mean().round(0))

# 6. JobSatisfaction wise Attrition
print("\n--- JobSatisfaction wise Attrition % ---")
print(df.groupby('JobSatisfaction')['Attrition'].apply(lambda x: (x=='Yes').mean()*100).round(1))

# 7. Age Group
print("\n--- Age Group wise Attrition ---")
df['AgeGroup'] = pd.cut(df['Age'], bins=[18,25,35,45,60], labels=['18-25','26-35','36-45','46-60'])
print(df.groupby('AgeGroup', observed=True)['Attrition'].apply(lambda x: (x=='Yes').mean()*100).round(1))

import matplotlib.pyplot as plt

# Graph 1: OverTime vs Attrition
plt.figure(figsize=(6,4))
df.groupby('OverTime')['Attrition'].apply(lambda x: (x=='Yes').mean()*100).plot(kind='bar', color=['green','red'])
plt.title('OverTime vs Attrition %')
plt.ylabel('Attrition %')
plt.savefig('overtime_attrition.png')
print("Graph saved!")
