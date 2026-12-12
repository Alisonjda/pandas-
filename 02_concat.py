# %%

import pandas as pd 

df = pd.DataFrame({
    "clientes" : [1,2,3,4,5],
    "nome" : ["Alison", "Jose","Ana", "Marli", "Luan"],}
)

df_2 = pd.DataFrame({
    "clientes" : [6,7,8],
    "nome" : ["cozato", "laura", "dan"],
    "idade" : [32,29,31]
})

df_03 = pd.DataFrame({
    "idades" : [23,34,23,12,42]
})


df_2
df
# %%

df_03 = df_03.sort_values(by="idades").reset_index(drop=True)
df_03

# %%

# O CONCAT ESPERA UMA LISTA DE DATAframe

dfs = [df, df_2]

pd.concat(dfs, ignore_index=True) 

# %%

pd.concat([df,df_03], axis=1)