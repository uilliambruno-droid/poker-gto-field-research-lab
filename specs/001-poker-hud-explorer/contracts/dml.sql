INSERT INTO proveniencia (
    proveniencia_id, amostra_id, fonte, versao, licenca,
    filtros_json, data_acesso, configuracao_hash
) VALUES (
    'prov-exemplo', 'amostra-exemplo', 'takara-ai/poker_hands',
    NULL, NULL, '{}', CURRENT_TIMESTAMP, NULL
);

SELECT
    amostra_id,
    SUM(registros_totais) AS registros_totais,
    SUM(nulos) AS nulos,
    SUM(desconhecidos) AS desconhecidos,
    SUM(incompativeis) AS incompativeis,
    SUM(descartados) AS descartados
FROM diagnostico_qualidade
WHERE amostra_id = 'amostra-exemplo'
GROUP BY amostra_id;

SELECT
    posicao,
    nome_metrica,
    valor_percentual,
    oportunidades,
    denominador,
    registros_excluidos
FROM metrica_resultado
WHERE amostra_id = 'amostra-exemplo'
  AND estado = 'DISPONÍVEL'
ORDER BY posicao, nome_metrica;

SELECT
    posicao,
    nome_metrica,
    motivo_indisponibilidade
FROM metrica_resultado
WHERE amostra_id = 'amostra-exemplo'
  AND estado != 'DISPONÍVEL';
