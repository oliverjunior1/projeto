import pandas as pd
import pyodbc
import configparser

# =========================
# CONFIGURAÇÃO
# =========================

config = configparser.ConfigParser()
config.read('../config/config.ini')

server = config['database']['server']
database = config['database']['database']
username = config['database']['username']
password = config['database']['password']
schema = config['database']['schema']
table = config['database']['table']

# =========================
# CONEXÃO SQL SERVER
# =========================

conn = pyodbc.connect(
    f'DRIVER={{SQL Server}};'
    f'SERVER={server};'
    f'DATABASE={database};'
    f'UID={username};'
    f'PWD={password}'
)

cursor = conn.cursor()
# =========================
# IMPORTAÇÃO DO CSV
import os
import requests
import pandas as pd
import pyodbc
import configparser

# ==========================
# BAIXA O CSV SE NECESSÁRIO
# ==========================

url = "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-dados-cadastrais-das-revendas-de-gas-liquefeito-de-petroleo-glp/cadastro-revendas-glp.csv"

arquivo = "../dados/cadastro-revendas-glp.csv"

if not os.path.exists(arquivo):

    print("Baixando arquivo da ANP...")

    r = requests.get(url)

    with open(arquivo, "wb") as f:
        f.write(r.content)

    print("Download concluído!")

# ==========================
# LÊ O CSV
# ==========================

df = pd.read_csv(
    arquivo,
    sep=';',
    encoding='latin1'
)

print(df.head())

# ==========================
# CONEXÃO COM SQL SERVER
# ==========================

config = configparser.ConfigParser()
config.read('../config/config.ini')

server = config['database']['server']
database = config['database']['database']
username = config['database']['username']
password = config['database']['password']

# =========================
# LEITURA CSV
# =========================

arquivo = '../dados/cadastro-revendas-glp.csv'

df = pd.read_csv(
    arquivo,
    sep=';',
    encoding='latin1'
)

# ajuste dos nomes conforme CSV ANP

for _, row in df.iterrows():

    cursor.execute(f"""
        INSERT INTO {schema}.{table}
        (
            cnpj,
            razao_social,
            nome_fantasia,
            endereco,
            numero,
            complemento,
            bairro,
            cep,
            municipio,
            uf,
            ddd,
            telefone,
            autorizacao,
            data_publicacao
        )
        VALUES
        (
            ?,?,?,?,?,?,?,?,?,?,?,?,?
        )
    """,

    row['CNPJ'],
    row['RAZAO SOCIAL'],
    row['NOME FANTASIA'],
    row['ENDEREÇO'],
    row['NÚMERO'],
    row['COMPLEMENTO'],
    row['BAIRRO'],
    row['CEP'],
    row['MUNICÍPIO'],
    row['UF'],
    row['DDD'],
    row['TELEFONE'],
    row['AUTORIZAÇÃO'],
    row['DATA DA PUBLICAÇÃO']
    )

conn.commit()

cursor.close()
conn.close()

print("Importação concluída.")