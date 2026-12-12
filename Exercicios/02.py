# %%

import pandas as pd 

# QUEM TEVE MAIS TRANSAÇÂO DE STREAK ?
# STREAK == PRODUTO 
# %%
transacoes = pd.read_csv("../data/transacoes.csv", sep= ";")
transacoes.head(5)

# %%
transacao_produto = pd.read_csv("../data/transacao_produto.csv", sep=";")
transacao_produto.head(5)

# %%
produtos = pd.read_csv("../data/produtos.csv", sep=";")
produtos

# %%

cliente_transacao_produto =  transacoes.merge(
                transacao_produto,
                 how="left",
                 on="IdTransacao",
                 )
# %%

cliente_transacao_produto[["IdCliente", "IdTransacao", "IdProduto"]]

df_full = cliente_transacao_produto.merge(
    produtos,
    how="left",
    on=["IdProduto"])             

df_full = df_full[df_full["DescNomeProduto"] == "Presença Streak"] 
df_full    
# %%


(df_full.groupby(by= "IdCliente")["IdTransacao"]
        .count()
        .sort_values(ascending=False)
        .head(1)
        )


# %%

produtos = produtos[produtos["DescNomeProduto"] == "Presença Streak"]

