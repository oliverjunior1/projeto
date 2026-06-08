CREATE TABLE tb_revendas_anp
(
    id BIGINT IDENTITY(1,1) PRIMARY KEY,

    cnpj VARCHAR(20),
    razao_social VARCHAR(250),
    nome_fantasia VARCHAR(250),

    endereco VARCHAR(300),
    numero VARCHAR(20),
    complemento VARCHAR(150),
    bairro VARCHAR(150),

    cep VARCHAR(20),

    municipio VARCHAR(150),
    uf CHAR(2),

    ddd VARCHAR(5),
    telefone VARCHAR(30),
    fax VARCHAR(30),

    autorizacao VARCHAR(50),
    data_publicacao DATE
);