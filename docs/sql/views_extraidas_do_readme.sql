-- [EXTRAÍDO 2026-12 reorganização] Cópia dos blocos SQL das views (seção 6.1 a 6.9) de docs/historico/README-original.md. Versão executável: sql/02_views_analiticas.sql
-- ### 6.1 Patrimônio Médio por Cargo (`vw_patrimonio_medio_cargo`)
CREATE OR REPLACE VIEW vw_patrimonio_medio_cargo AS
WITH patrimonio_por_candidato AS (
    SELECT
        c.sq_candidato,
        c.ds_cargo,
        COALESCE(SUM(b.vr_bem_candidato), 0) AS total_bens
    FROM candidato c
    LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
    GROUP BY c.sq_candidato, c.ds_cargo
)
SELECT
    ds_cargo AS cargo,
    COUNT(sq_candidato) AS qtd_candidatos,
    ROUND(AVG(total_bens), 2) AS patrimonio_medio,
    MAX(total_bens) AS maior_patrimonio
FROM patrimonio_por_candidato
GROUP BY ds_cargo
ORDER BY patrimonio_medio DESC;

-- ### 6.2 Reeleição vs. Novos Candidatos (`vw_patrimonio_reeleicao_vs_novos`)
CREATE OR REPLACE VIEW vw_patrimonio_reeleicao_vs_novos AS
WITH patrimonio_por_candidato AS (
    SELECT
        c.sq_candidato,
        c.ds_cargo,
        CASE
            WHEN (c.ds_cargo = 'PREFEITO' AND c.ds_ocupacao ILIKE '%PREFEITO%')
              OR (c.ds_cargo = 'VEREADOR' AND c.ds_ocupacao ILIKE '%VEREADOR%')
                THEN 'Tentando Reeleição'
            ELSE 'Novo Candidato / Outra Ocupação'
        END AS perfil_candidatura,
        COALESCE(SUM(b.vr_bem_candidato), 0) AS patrimonio_total
    FROM candidato c
    LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
    WHERE c.ds_cargo IN ('PREFEITO', 'VEREADOR')
    GROUP BY c.sq_candidato, c.ds_cargo, c.ds_ocupacao
)
SELECT
    ds_cargo AS cargo,
    perfil_candidatura,
    COUNT(sq_candidato) AS qtd_candidatos,
    ROUND(AVG(patrimonio_total), 2) AS patrimonio_medio,
    MAX(patrimonio_total) AS maior_patrimonio
FROM patrimonio_por_candidato
GROUP BY ds_cargo, perfil_candidatura
ORDER BY ds_cargo, patrimonio_medio DESC;

-- ### 6.3 Total Arrecadado por Origem e Recursos Próprios (`vw_receita_por_origem`)
CREATE OR REPLACE VIEW vw_receita_por_origem AS
SELECT
    ds_origem_receita AS origem_receita,
    COUNT(sq_receita) AS qtd_doacoes,
    SUM(vr_receita) AS total_arrecadado,
    ROUND((SUM(vr_receita) * 100.0 / SUM(SUM(vr_receita)) OVER ()), 2) AS percentual_total
FROM receita
GROUP BY ds_origem_receita
ORDER BY total_arrecadado DESC;

-- ### 6.4 Repasse Partidário por Faixa Patrimonial (`vw_repasse_partidario_por_patrimonio`)
CREATE OR REPLACE VIEW vw_repasse_partidario_por_patrimonio AS
WITH patrimonio_candidato AS (
    SELECT
        c.sq_candidato,
        c.ds_cargo,
        COALESCE(SUM(b.vr_bem_candidato), 0) AS patrimonio_total
    FROM candidato c
    LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
    GROUP BY c.sq_candidato, c.ds_cargo
),
verba_partidaria_candidato AS (
    SELECT
        sq_candidato,
        SUM(vr_receita) AS total_verba_partido
    FROM receita
    WHERE ds_origem_receita ILIKE '%PARTIDO%'
       OR ds_fonte_receita ILIKE '%FUNDO%'
    GROUP BY sq_candidato
),
classificacao AS (
    SELECT
        p.sq_candidato,
        p.patrimonio_total,
        COALESCE(v.total_verba_partido, 0) AS verba_recebida,
        CASE
            WHEN p.patrimonio_total = 0 THEN '1. Sem bens declarados (R$ 0)'
            WHEN p.patrimonio_total <= 100000 THEN '2. Até R$ 100 mil'
            WHEN p.patrimonio_total <= 500000 THEN '3. De R$ 100 mil a R$ 500 mil'
            WHEN p.patrimonio_total <= 1000000 THEN '4. De R$ 500 mil a R$ 1 milhão'
            ELSE '5. Acima de R$ 1 milhão'
        END AS faixa_patrimonial
    FROM patrimonio_candidato p
    LEFT JOIN verba_partidaria_candidato v ON p.sq_candidato = v.sq_candidato
)
SELECT
    faixa_patrimonial,
    COUNT(sq_candidato) AS qtd_candidatos,
    ROUND(AVG(patrimonio_total), 2) AS patrimonio_medio_faixa,
    SUM(verba_recebida) AS total_verba_repassada,
    ROUND(AVG(verba_recebida), 2) AS media_verba_por_candidato
FROM classificacao
GROUP BY faixa_patrimonial
ORDER BY faixa_patrimonial;

-- ### 6.5 Perfil dos Bens Declarados por Cargo (`vw_perfil_bens_por_cargo`)
CREATE OR REPLACE VIEW vw_perfil_bens_por_cargo AS
SELECT
    c.ds_cargo AS cargo,
    b.ds_tipo_bem_candidato AS categoria_bem,
    COUNT(*) AS qtd_bens,
    SUM(b.vr_bem_candidato) AS valor_total_categoria,
    ROUND(AVG(b.vr_bem_candidato), 2) AS valor_medio_bem,
    ROUND(
        (SUM(b.vr_bem_candidato) * 100.0) /
        SUM(SUM(b.vr_bem_candidato)) OVER (PARTITION BY c.ds_cargo),
        2
    ) AS percentual_no_cargo
FROM candidato c
JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
GROUP BY c.ds_cargo, b.ds_tipo_bem_candidato
ORDER BY c.ds_cargo, valor_total_categoria DESC;

-- ### 6.6 Eleitos com Patrimônio Acima da Média do Cargo (`vw_eleitos_acima_media_patrimonio`)
CREATE OR REPLACE VIEW vw_eleitos_acima_media_patrimonio AS
WITH patrimonio_candidato AS (
    SELECT
        c.sq_candidato,
        c.nm_urna_candidato,
        c.ds_cargo,
        c.ds_sit_tot_turno,
        p.sg_partido,
        m.nm_ue AS municipio,
        COALESCE(SUM(b.vr_bem_candidato), 0) AS patrimonio_total
    FROM candidato c
    JOIN partido p ON c.nr_partido = p.nr_partido
    JOIN municipio m ON c.sg_ue = m.sg_ue
    LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
    GROUP BY c.sq_candidato, c.nm_urna_candidato, c.ds_cargo, c.ds_sit_tot_turno, p.sg_partido, m.nm_ue
),
media_por_cargo AS (
    SELECT
        ds_cargo,
        ROUND(AVG(patrimonio_total), 2) AS media_cargo
    FROM patrimonio_candidato
    GROUP BY ds_cargo
)
SELECT
    pc.nm_urna_candidato,
    pc.ds_cargo,
    pc.sg_partido,
    pc.municipio,
    pc.ds_sit_tot_turno AS status_eleicao,
    pc.patrimonio_total,
    mc.media_cargo AS media_patrimonio_cargo
FROM patrimonio_candidato pc
JOIN media_por_cargo mc ON pc.ds_cargo = mc.ds_cargo
WHERE pc.ds_sit_tot_turno ILIKE 'ELEITO%'
  AND pc.patrimonio_total > mc.media_cargo
ORDER BY pc.ds_cargo, pc.patrimonio_total DESC;

-- ### 6.7 Tipo de Bem Mais Frequente por Cargo (`vw_tipo_bem_mais_frequente_cargo`)
CREATE OR REPLACE VIEW vw_tipo_bem_mais_frequente_cargo AS
WITH ranking_bens AS (
    SELECT
        c.ds_cargo AS cargo,
        b.ds_tipo_bem_candidato AS tipo_bem,
        COUNT(*) AS quantidade,
        SUM(b.vr_bem_candidato) AS valor_total_categoria,
        RANK() OVER (PARTITION BY c.ds_cargo ORDER BY COUNT(*) DESC) AS posicao
    FROM bem_candidato b
    JOIN candidato c ON b.sq_candidato = c.sq_candidato
    GROUP BY c.ds_cargo, b.ds_tipo_bem_candidato
)
SELECT
    cargo,
    tipo_bem AS bem_mais_frequente,
    quantidade,
    valor_total_categoria
FROM ranking_bens
WHERE posicao = 1
ORDER BY quantidade DESC;

-- ### 6.8 Ranking de Patrimônio Total por Candidato (`vw_patrimonio_total_candidato`)
CREATE OR REPLACE VIEW vw_patrimonio_total_candidato AS
SELECT
    c.sq_candidato,
    c.nm_urna_candidato,
    c.ds_cargo,
    m.nm_ue AS municipio,
    COALESCE(SUM(b.vr_bem_candidato), 0) AS patrimonio_total
FROM candidato c
JOIN municipio m ON c.sg_ue = m.sg_ue
LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
GROUP BY c.sq_candidato, c.nm_urna_candidato, c.ds_cargo, m.nm_ue
ORDER BY patrimonio_total DESC;

-- ### 6.9 Candidatos sem Bens Declarados e Taxa de Sucesso Eleitoral (`vw_candidatos_sem_bens`)
CREATE OR REPLACE VIEW vw_candidatos_sem_bens AS
SELECT
    c.sq_candidato,
    c.nm_urna_candidato,
    c.ds_cargo,
    p.sg_partido,
    m.nm_ue AS municipio,
    c.ds_sit_tot_turno AS status_eleicao
FROM candidato c
JOIN partido p ON c.nr_partido = p.nr_partido
JOIN municipio m ON c.sg_ue = m.sg_ue
WHERE NOT EXISTS (
    SELECT 1
    FROM bem_candidato b
    WHERE b.sq_candidato = c.sq_candidato
)
ORDER BY m.nm_ue, c.nm_urna_candidato;

WITH status_patrimonial AS (
    SELECT
        c.sq_candidato,
        c.ds_sit_tot_turno,
        CASE
            WHEN EXISTS (
                SELECT 1
                FROM bem_candidato b
                WHERE b.sq_candidato = c.sq_candidato
            ) THEN 'Com Bens Declarados'
            ELSE 'Sem Bens Declarados'
        END AS perfil_patrimonial
    FROM candidato c
)
SELECT
    perfil_patrimonial,
    COUNT(*) AS total_candidatos,
    COUNT(*) FILTER (WHERE ds_sit_tot_turno ILIKE 'ELEITO%') AS qtd_eleitos,
    ROUND((COUNT(*) FILTER (WHERE ds_sit_tot_turno ILIKE 'ELEITO%') * 100.0) / COUNT(*), 2) AS pct_eleitos,
    COUNT(*) FILTER (WHERE ds_sit_tot_turno NOT ILIKE 'ELEITO%' OR ds_sit_tot_turno IS NULL) AS qtd_nao_eleitos,
    ROUND((COUNT(*) FILTER (WHERE ds_sit_tot_turno NOT ILIKE 'ELEITO%' OR ds_sit_tot_turno IS NULL) * 100.0) / COUNT(*), 2) AS pct_nao_eleitos
FROM status_patrimonial
GROUP BY perfil_patrimonial
ORDER BY pct_eleitos DESC;

