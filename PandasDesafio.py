import pandas as pd 
from pathlib import Path #biblioteca para manipulação de arquivos

df = pd.read_csv("ClassicDisco.csv") #rows = linhas    #columns = Colunas

pd.options.display.min_rows = 10 
pd.options.display.max_rows = 10
arquivo = Path("df5.csv") # verifica se o arquivo df5.csv existe, caso exista exibe a mensa
if arquivo.exists():
    print("O arquivo df5.csv lá existe.")

else:
   df[["Artist", "Track", "Popularity"]].to_csv("df5.csv", index=False)



