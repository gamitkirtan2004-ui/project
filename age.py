import pandas as pd

data = {
    'Age': [18, 19, 20, 19, 18,
            21, 20, 19, 85]
}

df = pd.DataFrame(data)

print(df)
import matplotlib.pyplot as plt

plt.boxplot(df['Age'])

plt.title('Age Outlier Detection')

plt.show()
Q1 = df['Age'].quantile(0.25)

Q3 = df['Age'].quantile(0.75)

IQR = Q3 - Q1

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
lower = Q1 - 1.5 * IQR

upper = Q3 + 1.5 * IQR

print("Lower Limit:", lower)

print("Upper Limit:", upper)

outliers = df[
    (df['Age'] < lower) |
    (df['Age'] > upper)
]

print(outliers)

df_clean = df[
    (df['Age'] >= lower) &
    (df['Age'] <= upper)
]

print(df_clean)
