# %%

import pandas as pd 

transacoes = pd.read_csv("../data/transacoes.csv", sep=';')
transacoes.head(5)

# %%
clientes = pd.read_csv("../data/clientes.csv", sep= ";")
clientes.head(5)

# %%

# MERGE PARA DAR UM "GROUP BY" NAS TABELAS 

# HOW="left" == INNER JOIN 
# "ON=" ligação com a FK

transacoes.merge(right=clientes,
                 how= "left",
                left_on=["IdCliente"],
                right_on=["idCliente"],
                suffixes=["transacao", "clientes"]
                )

# "_x ou _y == redundancia" suffixes para renomear


# %%

# teste

df_1 = pd.DataFrame({
    "trasacao" : [1,2,3,4,5],
    "idcliente" : [1,2,3,2,2],
    "valor" : [10,45,32,17,87],
})

df_2 = pd.DataFrame({
    "id" : [1,2,3,4],
    "nome" : ["teo", "nah", "mah", "joses"],
})

df_1.merge(df_2, left_on=["idcliente"], right_on=["id"],
           how="left")