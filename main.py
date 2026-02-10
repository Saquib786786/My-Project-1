import pandas as pd

# 
df = pd.read_csv('data.csv')

# 2. Inspect the data (head and types)

print("--- First 5 Rows ---")
print(df.head())
print("\n--- Data Types ---")
print(df.dtypes)


print("\n--- Summary Statistics ---")
print(df.describe())


high_scores = df[df['Score'] > 80]
print("\n--- High Scorers ---")
print(high_scores)


high_scores.to_csv('top_results.csv', index=False)
print("\nDone! Check your sidebar for top_results.csv")
print("\n--- Summary Statistics ---")
print(df.describe())  

print(f"\nMedian Score: {df['Score'].median()}")