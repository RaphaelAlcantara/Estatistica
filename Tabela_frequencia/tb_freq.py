#%%
import pandas as pd

df = pd.read_csv("data/points_tmw.csv")
df.head()

#%%
df['descProduto'].value_counts()
# %%
