-- [EXTRAÍDO 2026-12 reorganização] Cópia do bloco DDL da seção 5.2 de docs/historico/README-original.md (linhas 182-262). Versão executável: sql/01_ddl_tabelas.sql
CREATE TABLE eleicao (
    cd_eleicao INT PRIMARY KEY,
    nr_turno INT,
    nm_tipo_eleicao VARCHAR(100),
    dt_eleicao DATE
);

CREATE TABLE partido (
    nr_partido INT PRIMARY KEY,
    sg_partido VARCHAR(20),
    nm_partido VARCHAR(150),
    nm_federacao VARCHAR(150)
);

CREATE TABLE municipio (
    sg_ue INT PRIMARY KEY,
    nm_ue VARCHAR(150),
    sg_uf CHAR(2)
);

CREATE TABLE doador (
    id_doador INT PRIMARY KEY,
    nm_doador VARCHAR(200),
    nm_doador_rfb VARCHAR(200),
    nr_cpf_cnpj_doador VARCHAR(20)
);

CREATE TABLE candidato (
    sq_candidato BIGINT PRIMARY KEY,
    nm_candidato VARCHAR(200),
    ds_cargo VARCHAR(100),
    ds_genero VARCHAR(50),
    nm_urna_candidato VARCHAR(200),
    nr_candidato INT,
    ds_sit_tot_turno VARCHAR(100),
    ds_cor_raca VARCHAR(50),
    ds_grau_instrucao VARCHAR(150),
    ds_ocupacao VARCHAR(150),
    cd_eleicao INT,
    nr_partido INT,
    sg_ue INT,
    CONSTRAINT fk_cand_eleicao FOREIGN KEY (cd_eleicao) REFERENCES eleicao(cd_eleicao),
    CONSTRAINT fk_cand_partido FOREIGN KEY (nr_partido) REFERENCES partido(nr_partido),
    CONSTRAINT fk_cand_municpio FOREIGN KEY (sg_ue) REFERENCES municipio(sg_ue)
);

CREATE TABLE bem_candidato (
    nr_ordem_bem_candidato INT,
    sq_candidato BIGINT,
    cd_tipo_bem_candidato INT,
    ds_tipo_bem_candidato VARCHAR(200),
    ds_bem_candidato TEXT,
    vr_bem_candidato NUMERIC(15,2),
    PRIMARY KEY (nr_ordem_bem_candidato, sq_candidato),
    CONSTRAINT fk_bem_candidato FOREIGN KEY (sq_candidato) REFERENCES candidato(sq_candidato)
);

CREATE TABLE despesa (
    sq_despesa BIGINT PRIMARY KEY,
    data_despesa DATE,
    ds_despesa TEXT,
    valor_despesa NUMERIC(15,2),
    tp_registro_despesa VARCHAR(100),
    sq_candidato BIGINT,
    CONSTRAINT fk_despesa_candidato FOREIGN KEY (sq_candidato) REFERENCES candidato(sq_candidato)
);

CREATE TABLE receita (
    sq_receita BIGINT PRIMARY KEY,
    vr_receita NUMERIC(15,2),
    dt_receita DATE,
    ds_origem_receita VARCHAR(150),
    ds_fonte_receita VARCHAR(150),
    ds_especie_receita VARCHAR(150),
    sq_candidato BIGINT,
    id_doador INT,
    CONSTRAINT fk_receita_candidato FOREIGN KEY (sq_candidato) REFERENCES candidato(sq_candidato),
    CONSTRAINT fk_receita_doador FOREIGN KEY (id_doador) REFERENCES doador(id_doador)
);
