# Implementation Plan: Explorador Remoto e HUD Descritivo de Poker

**Branch**: `001-poker-hud-explorer` | **Date**: 2026-12-23 | **Spec**: [spec.md](./spec.md)

## Summary

Construir a primeira entrega como explorador remoto incremental do dataset
`takara-ai/poker_hands`, com amostragem reproduzível estratificada por fonte e
variante, validação estatística conservadora e dashboard Streamlit por posição.
A primeira entrega deve ser limitada a cash games inequívocos e calcular RFI,
VPIP, PFR, limp, 3-Bet e Fold to 3-Bet somente com oportunidades verificáveis.

## Technical Context

**Language/Version**: Python 3.11 ou superior.

**Primary Dependencies**:

- Hugging Face Dataset Viewer API: metadados, schema, splits e lotes remotos.
- DuckDB: armazenamento analítico local, consultas SQL, amostras e DDL/DML.
- Polars: streaming e transformação eficiente de dados tabulares em lotes.
- Pydantic: validação de contratos e modelos de entrada.
- Streamlit: página web e dashboard por posição.
- Plotly: gráficos interativos.
- Pytest: testes unitários, de contrato e integração.
- Parquet: formato local de amostras reproduzíveis.

Pandas não será dependência inicial: Polars atende melhor o fluxo por lotes com
baixo consumo de memória. A biblioteca será revisada somente se um requisito real
exigir compatibilidade não fornecida por Polars.

**Storage**:

- Metadados e registros capturados localmente em Parquet.
- Arquivos DuckDB contendo amostra, modelo relacional e resultados.
- Proveniência, licença conhecida, filtros e sementes em metadados JSON.
- Nenhum download integral por padrão.

**Testing**: Pytest com testes de parser, Pydantic, limpeza, SQL, métricas,
integridade de amostra e interface sem dados externos em testes unitários.

**Target Platform**: navegador moderno local ou ambiente acadêmico com acesso
HTTP à Hugging Face.

**Project Type**: aplicação web única com módulos Python separados e relatório
acadêmico em português brasileiro.

**Performance Goals**:

- Metadados e schema disponíveis em até 3 minutos.
- Consultas iniciais limitadas a 100 registros por lote.
- Uma amostra fixa deve ser reutilizável sem reconsulta da fonte.
- Indicadores devem indicar amostra, oportunidades e exclusões.

**Constraints**:

- Sem download integral.
- Sem inferências não sustentadas.
- Sem dados de torneio na análise principal da Fase 1.
- Sem GTO ou comparação GTO versus Field.
- Dependências novas exigem justificativa técnica e acadêmica.

**Scale/Scope**: primeiro uso acadêmico com amostras pequenas a médias; não
dimensionar para concorrência alta nesta fase.

## Constitution Check

*GATE: Deve passar antes da pesquisa e novamente após o desenho.*

- Integridade: dados brutos capturados, transformações registradas e descarte
  explicado. PASSA.
- Rastreabilidade: fonte, versão, licença conhecida, captura e filtros registrados.
  PASSA.
- Reprodutibilidade: amostra estratificada com semente, configurações e versão.
  PASSA.
- Modularidade: onze módulos independentes descritos neste plano. PASSA.
- Eficiência: API Viewer, streaming/Parquet e lotes pequenos. PASSA.
- Transparência: observados, ausentes, desconhecidos e estimados separados.
  PASSA.
- Qualidade: Pytest obrigatório para parser, métricas e estatística. PASSA.
- Documentação: artefatos em português brasileiro. PASSA.
- Rigor estatístico: amostra, denominadores, hipóteses e limitações registrados.
  PASSA.
- Modelagem relacional: modelo conceitual, lógico, ER, DDL e DML planejados.
  PASSA.
- Aprovação prévia: não há implementação nesta fase. PASSA.

## Arquitetura Modular

### Fluxo de dados

1. Conexão consulta metadados, schema e splits pela Dataset Viewer API.
2. Ingestão solicita lotes de até 100 registros e IDs estáveis.
3. Parsing preserva o campo bruto original e registra erros.
4. Limpeza separa nulos, vazios, desconhecidos e valores incompatíveis.
5. Normalização converte campos observados para os modelos internos.
6. Validação aplica Pydantic e regras de elegibilidade sem corrigir silenciosamente.
7. Modelagem relaciona dataset, mão, jogador, ação e amostra em DuckDB.
8. Análise estatística calcula coberturas e distribuições.
9. Motor de métricas calcula apenas denominadores confirmados.
10. Relatórios registram observações, limitações e evidências.
11. Interface Streamlit apresenta dashboard por posição com filtros e Plotly.

### Estrutura planejada

```text
src/
├── dataset_connection/
├── ingestion/
├── parsing/
├── cleaning/
├── normalization/
├── validation/
├── modeling/
├── statistical_analysis/
├── poker_metrics/
├── reporting/
└── interface/

tests/
├── unit/
├── contract/
├── integration/
└── fixtures/

docs/
├── academic/
├── conceptual/
└── logical/

specs/001-poker-hud-explorer/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
└── tasks.md
```

**Structure Decision**: projeto Python modular único. A separação por módulo
substitui microserviços nesta fase, reduzindo custo operacional sem violar
modularidade ou testabilidade.

## Fluxo Acadêmico

Cada incremento deve produzir modelo conceitual e lógico, diagrama ER, scripts
DDL e DML, análise exploratória, tratamento de nulos e exceções, medidas de
posição e variabilidade, testes de hipótese documentados e relatório acadêmico
em português brasileiro.

Os formatos de mesa, posições e hipóteses não aprovadas dependem da estrutura
efetivamente observada no dataset e devem ser registrados sem inferência.

## Contratos Internos

Os contratos de entrada e saída serão definidos em `contracts/` para metadados,
lotes, amostras, diagnóstico de qualidade e resultados de métricas. Nenhum
endpoint público remoto será criado nesta fase.

## Complexity Tracking

Nenhuma exceção constitucional foi necessária. As tecnologias do plano são
limitadas às apresentadas pelo usuário e justificadas pelos módulos correspondentes.
