# %%

import pandas as pd 

transacoes = pd.read_csv("../data/transacoes.csv", sep=";")
transacoes.head(3)

# %%
# group by para agrupar os registros e com um colchete traz uma series

transacoes.groupby(by="IdCliente")["IdTransacao"].count()

# %%
# Com dois cochetes traz um DataFrama
# dessa forma o Idcliente fica como index, para resolver "as_index=False"

transacoes.groupby(by="IdCliente", as_index=False)[["IdTransacao"]].count()

# %%

# qtde_transacoes
# total_pontos
# pontos / transacoes

# em mais de uma estatistica add o ".agg"
# e em formato de dicionario para cada coluna

summary = transacoes.groupby(by="IdCliente", as_index=False).agg({
    "IdTransacao" : ["count"],
    "QtdePontos" : ["sum", "mean"]
    })

summary 

# %%

summary[("QtdePontos", "mean")]

# %%

