# Modelo Conceitual e Lógico

## Modelo Conceitual

- **Dataset**: origem, identificador, versão conhecida, licença conhecida ou
  desconhecida, schema e splits.
- **RegistroBruto**: payload original da fonte, identificador no split, índice,
  hash e estado de parsing.
- **Amostra**: filtros, estratos, semente, tamanho solicitado, tamanho observado,
  versão da fonte e data de captura.
- **Split**: nome e relação com o dataset.
- **Mao**: identificador estável quando disponível, variante observada, modalidade,
  assentos, blinds, antes e estado de validação.
- **JogadorNaMao**: assento, posição observada ou não disponível, stack inicial
  observado e estado ativo.
- **Acao**: jogador, ordem, estágio, tipo observado e valor observado.
- **MetricaResultado**: nome, denominador, oportunidades, amostra, valor e estado
  disponível/não disponível.
- **DiagnosticoQualidade**: registros totais, nulos, desconhecidos, incompatíveis,
  descartados e motivos.
- **Proveniencia**: fonte, versão, licença, acesso, filtros, data e configuração.

### Relações

- Dataset 1:N Split e RegistroBruto.
- Amostra 1:N RegistroBruto selecionado.
- Amostra 1:1 Proveniencia.
- RegistroBruto 0..1:1 Mao normalizada.
- Mao 1:N JogadorNaMao e Acao.
- JogadorNaMao 1:N Acao.
- Amostra 1:N MetricaResultado e DiagnosticoQualidade.

## Modelo Lógico

```text
dataset(dataset_id, nome, origem, versao, licenca, schema_hash, capturado_em)
split(split_id, dataset_id, nome)
registro_bruto(registro_id, dataset_id, split_id, indice_split,
               payload_hash, payload_json, estado_parsing)
amostra(amostra_id, dataset_id, tamanho_solicitado, tamanho_observado,
        configuracao_json, semente, criada_em)
registro_amostra(amostra_id, registro_id)
mao(mao_id, registro_id, variante, modalidade, quantidade_assentos,
    small_blind, big_blind, antes, stack_efetivo_bb, estado_validacao)
jogador_na_mao(jogador_mao_id, mao_id, assento, posicao, ativo,
               stack_inicial, stack_efetivo_bb)
acao(acao_id, mao_id, jogador_mao_id, ordem, etapa,
     tipo, valor, estado_validacao)
metrica_resultado(metrica_id, amostra_id, mao_id, posicao,
                  nome_metrica, oportunidades, denominador,
                  valor_percentual, estado, motivo_indisponibilidade,
                  registros_excluidos)
diagnostico_qualidade(diagnostico_id, amostra_id, campo,
                      registros_totais, nulos, desconhecidos,
                      incompativeis, descartados, motivo)
proveniencia(proveniencia_id, amostra_id, fonte, versao, licenca,
             filtros_json, data_acesso, configuracao_hash)
```

### Regras de integridade

- RegistroBruto deve pertencer a Dataset e, quando conhecido, a Split.
- O payload original não pode ser alterado pela transformação.
- Mao normalizada só existe quando o registro permite identificação mínima.
- Acao exige Mao e referencia JogadorNaMao somente quando o jogador é conhecido.
- MetricaResultado não pode registrar `valor_percentual` determinado quando
  `estado` não é `DISPONÍVEL`.
- Stack efetivo não é estimado sem stacks e big blind observáveis.
- Amostra exige semente, filtros e Proveniencia.
- Dados de torneio não entram no conjunto analítico principal da Fase 1.

## Diagrama Entidade-Relacionamento

```mermaid
erDiagram
    DATASET ||--o{ SPLIT : possui
    DATASET ||--o{ REGISTRO_BRUTO : publica
    SPLIT ||--o{ REGISTRO_BRUTO : inclui
    AMOSTRA ||--|{ REGISTRO_AMOSTRA : seleciona
    REGISTRO_BRUTO ||--|{ REGISTRO_AMOSTRA : pertence
    AMOSTRA ||--|| PROVENIENCIA : registra
    REGISTRO_BRUTO o|--o| MAO : normaliza
    MAO ||--o{ JOGADOR_NA_MAO : participa
    MAO ||--o{ ACAO : possui
    JOGADOR_NA_MAO o|--o{ ACAO : realiza
    AMOSTRA ||--o{ METRICA_RESULTADO : produz
    AMOSTRA ||--o{ DIAGNOSTICO_QUALIDADE : avalia
```
