# %%

import pandas as pd 
import numpy as np

transacoes = pd.read_csv("../data/transacoes.csv", sep=";")
transacoes

# %%

def diff_amp(x: pd.Series):
    amplitude = x.max() - x.min()
    media = x.mean()
    return np.sqrt((amplitude - media)**2)

idades = pd.Series([23,34,23,46,43,23,12])

diff_amp(idades)

# %%

transacoes.groupby(by=["IdCliente"], as_index=False).agg
({
    "IdTransacao" :  ["count"],
    "QtdePontos" : ["sum", "mean", diff_amp]
})