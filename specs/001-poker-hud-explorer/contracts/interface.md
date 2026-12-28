# Contrato da Interface da Fase 1

## Página principal

A página inicial será um dashboard de estatísticas por posição.

### Elementos obrigatórios

- indicadores gerais da amostra;
- filtros por variante, número de jogadores, posição, fonte, blinds e stack
  efetivo em BB;
- tabela das seis métricas pré-flop por posição;
- distribuição de stacks;
- gráficos interativos;
- quantidade de oportunidades;
- quantidade de amostras e registros excluídos;
- diagnóstico de qualidade;
- distinção entre dados observados, ausentes, desconhecidos e estimados.

### Estados

- `CARREGANDO`: consulta ou processamento em progresso;
- `DISPONÍVEL`: indicadores calculados com denominador válido;
- `SEM_AMOSTRA`: filtros não produziram registros elegíveis;
- `NAO_DISPONÍVEL`: dados insuficientes para a métrica;
- `ERRO_FONTE`: fonte remota indisponível;
- `AMOSTRA_LOCAL`: reutilização da última amostra reproduzível.

### Contrato de métrica

```json
{
  "nome": "VPIP",
  "posicao": "não definida até observação",
  "amostra": 120,
  "oportunidades": 95,
  "denominador": 95,
  "valor_percentual": 24.2,
  "estado": "DISPONÍVEL",
  "motivo_indisponibilidade": null,
  "registros_excluidos": 25
}
```
