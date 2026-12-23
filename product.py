import pandas as pd
import numpy as np
data = {
    'Product': ['Laptop', 'Mobile', 'Tablet',
                'Monitor', 'Keyboard'],

    'Price': [45000, 20000, np.nan, 12000, 1500]
}

df = pd.DataFrame(data)

print(df)
print(df.isnull())
print(df.isnull().sum())
df['Price'] = df['Price'].fillna(df['Price'].mean())

print(df)
