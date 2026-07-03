"""Experiment"""

import numpy as np
import pandas as pd
import tabulate as t


file = pd.read_csv(r"D:\Datasets\Countries1.csv")
df = pd.DataFrame(file)
print(t.tabulate(df.head(),headers='keys',tablefmt='psql'))
