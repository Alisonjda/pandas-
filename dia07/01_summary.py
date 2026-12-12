# 

# %%

import pandas as pd

idades = [23,34,53,36,23,25,14,46,34,42,66,34,24,46,]
idades = pd.Series(idades)
idades

# %%

idades.sum()
# %%
idades.describe()

# %%

clientes = pd.read_csv("../data/clientes.csv", sep=";")
clientes.head()
# %%

clientes["flTwitch"].sum()

# %%
redes_sociais = ["flEmail", "flTwitch",	"flYouTube", "flBlueSky", "flInstagram",]

clientes[redes_sociais].sum()

# %%

clientes[["flTwitch", "flEmail"]].describe()