import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

BASE = os.path.dirname(__file__)
DATA = os.path.join(BASE, '..', 'data', 'salary_dataset_cleaned.csv')

df = pd.read_csv(DATA)
print(df.info())
print(df.describe())

# Example: save histogram for 'salary' if exists
if 'salary' in df.columns:
    plt.hist(df['salary'].dropna(), bins=20)
    plt.title('Salary histogram')
    plt.savefig(os.path.join(BASE, '..', 'screenshots', 'salary_hist.png'))
    plt.close()
