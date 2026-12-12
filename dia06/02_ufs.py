# %%

import pandas as pd 

url = "https://pt.wikipedia.org/wiki/Unidades_federativas_do_Brasil"

dfs = pd.read_html(url)
uf = dfs[1]


# %%

uf[""].replace(" ", "").replace(",",".")

# %%

def str_to_float(x:float);
    x = (x.replace(" ", "")
         .replace(",",".")
         .repalce("/xa0", "")
         )
    return float(x)

