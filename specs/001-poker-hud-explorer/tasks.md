# Tasks: Explorador Remoto e HUD Descritivo de Poker

**Input**: Documentos de design em `/specs/001-poker-hud-explorer/`

**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md),
[research.md](./research.md), [data-model.md](./data-model.md),
[contracts/](./contracts/), [quickstart.md](./quickstart.md)

**Organization**: As tarefas estão organizadas por história de usuário para permitir
implementação e validação independentes.

## Phase 1: Setup (Infraestrutura compartilhada)

- [X] T001 Criar a estrutura modular do projeto definida em `src/` e `tests/` em [plan.md](./plan.md)
- [X] T002 Criar `pyproject.toml` com Python >=3.11 e dependências necessárias: Hugging Face Dataset Viewer via HTTP, DuckDB, Polars, Pydantic, Streamlit, Plotly e Pytest
- [X] T003 [P] Criar configuração de Pytest em `pyproject.toml`
- [X] T004 [P] Criar arquivos `.env.example` e configuração de ambiente sem credenciais obrigatórias em `src/config.py`
- [X] T005 [P] Criar estrutura inicial de documentação acadêmica em `docs/academic/`, `docs/conceptual/` e `docs/logical/`
- [X] T006 [P] Criar fixtures mínimas reproduzíveis em `tests/fixtures/`

---

## Phase 2: Foundational (Pré-requisitos bloqueantes)

**Checkpoint**: Nenhuma história pode começar antes desta fase.

- [X] T007 Definir modelos Pydantic compartilhados para proveniência, amostra, registro bruto e estado de qualidade em `src/validation/models.py`
- [X] T008 [P] Implementar tratamento central de erros e estados observáveis em `src/validation/errors.py`
- [X] T009 [P] Implementar carregamento de configuração e parâmetros de consulta em `src/config.py`
- [X] T010 Criar utilitário de persistência Parquet e JSON em `src/ingestion/storage.py`
- [X] T011 Criar inicialização DuckDB e execução DDL em `src/modeling/database.py`
- [X] T012 Executar o DDL [contracts/ddl.sql](./contracts/ddl.sql) na base vazia DuckDB conforme `data-model.md`
- [X] T013 Criar funções de proveniência conforme `data-model.md`: Proveniencia.fonte, Proveniencia.versao, Proveniencia.licenca e Proveniencia.data_acesso em `src/dataset_connection/provenance.py`
- [X] T014 [P] Adicionar teste de criação da base vazia e integridade das chaves estrangeiras em `tests/contract/test_database_schema.py`
- [X] T015 [P] Adicionar teste dos estados de erro centralizados em `tests/unit/test_validation_errors.py`
- [X] T078 Registrar hipóteses H0 e alternativa aprovadas pelo usuário, nível de significância, amostra, denominador e limitações conforme FR-018-A em `docs/academic/hipoteses.md`; concluído com decisão registrada: não testar nesta entrega.

---

## Phase 3: User Story 1 - Explorar o Dataset Remotamente (Priority: P1) MVP

**Goal**: Consultar metadados, schema e lotes pequenos sem baixar o dataset completo.

**Independent Test**: Com mocks da Dataset Viewer API, obter metadados, schema,
split e amostra de até 100 registros sem salvar o conjunto completo.

### Tests for User Story 1

- [X] T016 [P] [US1] Criar contrato da conexão remota em `tests/contract/test_dataset_viewer_contract.py`
- [X] T017 [P] [US1] Criar teste de limite máximo de 100 registros em `tests/unit/test_ingestion_batch.py`
- [X] T018 [P] [US1] Criar teste de fallback quando licença, versão ou schema estiverem ausentes em `tests/unit/test_provenance.py`
- [X] T019 [P] [US1] Criar integração remota controlada por fixture em `tests/integration/test_remote_explorer.py`, com timeout configurável de até 3 minutos para cobertura de SC-001

### Implementation for User Story 1

- [X] T020 [P] [US1] Implementar consulta de metadados, splits e schema com timeout configurável em `src/dataset_connection/viewer_api.py`
- [X] T021 [P] [US1] Implementar modelos Pydantic de Dataset e Split segundo `data-model.md` em `src/validation/dataset_models.py`
- [X] T022 [P] [US1] Implementar leitura de lotes com limite estrito em `src/ingestion/batch_reader.py`
- [X] T023 [P] [US1] Implementar parsing de payload bruto preservando original em `src/parsing/raw_parser.py`
- [X] T024 [US1] Implementar persistência de RegistroBruto segundo `data-model.md` em `src/ingestion/raw_storage.py`
- [X] T025 [US1] Registrar `RegistroBruto.payload_hash`, `RegistroBruto.payload_json` e `RegistroBruto.estado_parsing` em `src/parsing/raw_parser.py`
- [X] T026 [US1] Integrar metadados e proveniência no fluxo remoto em `src/dataset_connection/viewer_api.py`
- [X] T027 [US1] Criar relatório inicial de disponibilidade técnica em `src/reporting/remote_report.py`

**Checkpoint**: US1 deve consultar, preservar e diagnosticar dados remotos sem download integral.

---

## Phase 4: User Story 2 - Avaliar a Viabilidade Estatística (Priority: P1)

**Goal**: Identificar quais reconstruções e métricas são observáveis sem inferência.

**Independent Test**: A partir de uma amostra fixture, o diagnóstico deve separar
observados, ausentes, desconhecidos e não disponíveis.

### Tests for User Story 2

- [X] T028 [P] [US2] Testar limpeza de nulos, vazios e valores incompatíveis em `tests/unit/test_cleaning.py`
- [X] T029 [P] [US2] Testar normalização de variantes, modalidade e assentos em `tests/unit/test_normalization.py`
- [X] T030 [P] [US2] Testar elegibilidade cash game em `tests/unit/test_cash_game_validation.py`
- [X] T031 [P] [US2] Testar normalização de ações pré-flop incompletas em `tests/unit/test_preflop_actions.py`
- [X] T032 [P] [US2] Testar cálculo do stack efetivo em `tests/unit/test_effective_stack.py`
- [X] T033 [P] [US2] Testar que métricas ambíguas não recebem valor determinado em `tests/unit/test_metric_availability.py`

### Implementation for User Story 2

- [X] T034 [P] [US2] Implementar limpeza e classificação de nulos em `src/cleaning/data_cleaner.py`
- [X] T035 [P] [US2] Implementar normalização observável em `src/normalization/record_normalizer.py`
- [X] T036 [P] [US2] Implementar validação de cash game, sem inferência de torneios, em `src/validation/eligibility.py`
- [X] T037 [P] [US2] Modelar Mao segundo `data-model.md` em `src/modeling/models.py`, incluindo `Mao.modalidade`, `Mao.quantidade_assentos`, `Mao.big_blind` e `Mao.stack_efetivo_bb`
- [X] T038 [P] [US2] Modelar JogadorNaMao segundo `data-model.md` em `src/modeling/models.py`, incluindo `JogadorNaMao.assento`, `JogadorNaMao.posicao`, `JogadorNaMao.ativo` e `JogadorNaMao.stack_inicial`
- [X] T039 [P] [US2] Modelar Acao segundo `data-model.md` em `src/modeling/models.py`, incluindo `Acao.ordem`, `Acao.etapa`, `Acao.tipo`, `Acao.jogador_mao_id` e `Acao.estado_validacao`
- [X] T040 [US2] Implementar diagnóstico de reconstrução de posição, stack e modalidade em `src/statistical_analysis/coverage_analysis.py`
- [X] T041 [US2] Implementar cálculo conservador do menor stack relevante em BB em `Mao.stack_efetivo_bb` e `Mao.big_blind` segundo `data-model.md`, em `src/poker_metrics/effective_stack.py`
- [X] T042 [US2] Implementar estado `DISPONÍVEL/NAO_DISPONÍVEL` em `src/poker_metrics/metric_result.py`
- [X] T043 [US2] Implementar validação das sequências pré-flop antes do cálculo em `src/poker_metrics/preflop_validator.py`
- [X] T077 [US2] Depende de T078. Não executado por decisão registrada: o usuário aprovou explicitamente não testar nesta entrega. Nenhuma hipótese foi inventada.

**Checkpoint**: US2 deve distinguir dados observáveis de reconstruções não disponíveis.

---

## Phase 5: User Story 3 - Filtrar e Consultar o HUD Descritivo (Priority: P2)

**Goal**: Entregar dashboard por posição com filtros, distribuição de stacks e
gráficos interativos.

**Independent Test**: Com uma amostra fixture fixa, aplicar filtros e verificar
consistência das contagens, denominadores e estados.

### Tests for User Story 3

- [X] T044 [P] [US3] Testar filtros por variante, assentos, posição, fonte e blinds em `tests/unit/test_filters.py`
- [X] T045 [P] [US3] Testar filtro de stack efetivo sem limite máximo em `tests/unit/test_stack_filter.py`
- [X] T046 [P] [US3] Testar amostra vazia sem inventar estatística e medir consistência em pelo menos 95% das combinações válidas em `tests/integration/test_empty_filter.py`
- [X] T047 [P] [US3] Testar RFI, VPIP, PFR, limp, 3-Bet e Fold to 3-Bet em `tests/unit/test_poker_metrics.py`

### Implementation for User Story 3

- [X] T048 [P] [US3] Criar amostra estratificada por fonte e variante em `src/ingestion/stratified_sampler.py`
- [X] T049 [P] [US3] Registrar `Amostra.semente` e `Amostra.configuracao_json` segundo `data-model.md` em `src/ingestion/stratified_sampler.py`
- [X] T050 [P] [US3] Implementar filtros por variante, assentos, posição, fonte e blinds em `src/interface/filters.py`
- [X] T051 [P] [US3] Implementar filtro de stack efetivo positivo sem limite máximo em `src/interface/filters.py`
- [X] T052 [US3] Implementar RFI, VPIP, PFR, limp, 3-Bet e Fold to 3-Bet em `src/poker_metrics/preflop_metrics.py`
- [X] T053 [US3] Exigir denominador e oportunidades observáveis em `MetricaResultado.oportunidades`, `MetricaResultado.denominador` e impedir valor determinado em `MetricaResultado.valor_percentual` ou estado não disponível em `MetricaResultado.estado` conforme `data-model.md` em `src/poker_metrics/metric_result.py`
- [X] T054 [US3] Implementar agregação por posição em `src/statistical_analysis/position_analysis.py`
- [X] T055 [US3] Implementar distribuição de stacks e medidas de posição/variabilidade em `src/statistical_analysis/distributions.py`
- [X] T056 [US3] Criar dashboard Streamlit por posição em `src/interface/app.py`
- [X] T057 [US3] Criar gráficos Plotly de métricas e distribuição de stacks em `src/interface/charts.py`

**Checkpoint**: US3 deve entregar dashboard funcional com filtros e estados conservadores.

---

## Phase 6: User Story 4 - Avaliar Qualidade e Produzir Evidência Acadêmica (Priority: P2)

**Goal**: Apresentar qualidade dos dados e relatório acadêmico reproduzível em
português brasileiro.

**Independent Test**: Reutilizar uma amostra fixa e reproduzir contagens, métricas,
diagnósticos e relatório em português.

### Tests for User Story 4

- [X] T058 [P] [US4] Testar diagnóstico de nulos, desconhecidos e descartados em `tests/unit/test_quality_diagnostics.py`
- [X] T059 [P] [US4] Testar DML de qualidade e métricas em `tests/contract/test_dml_contract.py`
- [X] T060 [P] [US4] Testar reprodutibilidade da amostra por semente em `tests/integration/test_reproducible_sample.py`
- [X] T061 [P] [US4] Testar relatório acadêmico em português sem seções vazias em `tests/unit/test_academic_report.py`

### Implementation for User Story 4

- [X] T062 [P] [US4] Implementar `DiagnosticoQualidade` segundo `data-model.md` em `src/reporting/quality_diagnostics.py`
- [X] T063 [P] [US4] Implementar persistência e consulta de Proveniencia em `src/reporting/provenance_store.py`
- [X] T064 [P] [US4] Implementar exportação DML dos resultados em `src/modeling/dml_writer.py`
- [X] T065 [US4] Implementar resumo acadêmico com amostra, denominadores e limitações em `src/reporting/academic_report.py`
- [X] T066 [US4] Implementar exportação técnica e relatório em português em `docs/academic/relatorio-primeira-entrega.md`
- [X] T067 [US4] Implementar indicadores de qualidade no dashboard em `src/interface/app.py`
- [X] T068 [US4] Integrar reutilização da amostra local ao dashboard em `src/interface/app.py`

**Checkpoint**: US4 deve produzir evidência acadêmica rastreável e reprodutível.

---

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T069 [P] Documentar modelo conceitual em `docs/conceptual/modelo-conceitual.md`
- [X] T070 [P] Documentar modelo lógico e diagrama ER em `docs/logical/modelo-logico.md`
- [X] T071 [P] Revisar e gerar versão acadêmica dos scripts DDL/DML em `docs/academic/ddl-dml.md`
- [X] T072 [P] Executar todos os testes de parser, métrica e estatística em `tests/`
- [X] T073 [P] Validar o guia completo em [quickstart.md](./quickstart.md)
- [X] T074 Adicionar tratamento de indisponibilidade da fonte remota sem perder amostra local em `src/dataset_connection/viewer_api.py`
- [X] T075 Atualizar documentação de execução em português em `README.md`
- [X] T076 Revisar o plano contra a constituição e confirmar ausência de GTO, comparação GTO versus Field e implementação futura em `specs/001-poker-hud-explorer/plan.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup: pode começar imediatamente.
- Foundational: bloqueia todas as histórias de usuário.
- T078 deve ser concluído antes de T077; os demais testes estatísticos da US2 são técnicos e não constituem teste de hipótese.
- US1 e US2: dependem da fundação e podem ser desenvolvidas em paralelo após ela.
- US3 depende de US1 e US2 para amostra, normalização e métricas.
- US4 depende de US1, US2 e US3 para proveniência, diagnóstico e resultados.
- Polish: depende de todas as histórias desejadas.

### User Story Dependencies

- **US1 (P1)**: independente após os pré-requisitos.
- **US2 (P1)**: independente de US1 em testes unitários, mas usa dados produzidos por US1.
- **US3 (P2)**: depende de amostra e métricas validadas em US1/US2.
- **US4 (P2)**: depende dos resultados das três histórias anteriores.

### Parallel Opportunities

- T003-T006 podem executar em paralelo.
- T008-T10 e T14-T15 podem executar em paralelo após os modelos iniciais.
- Cada conjunto de testes marcado [P] dentro de uma história pode executar em paralelo.
- US1 e US2 podem executar em paralelo após Phase 2.
- T069-T073 podem executar em paralelo no fechamento.

---

## Parallel Example: User Story 1

```text
T016 Teste de contrato da conexão
T017 Teste de lotes
T018 Teste de metadados ausentes
T019 Integração remota controlada
```

## Parallel Example: User Story 2

```text
T028 Teste de limpeza
T029 Teste de normalização
T030 Teste de elegibilidade
T031 Teste de ações pré-flop
T032 Teste de stack efetivo
T033 Teste de indisponibilidade de métrica
```

---

## Implementation Strategy

### MVP

O MVP é **User Story 1** mais a fundação necessária: acesso remoto, metadados,
schema, lotes de até 100 registros e preservação bruta.

1. Completar Setup.
2. Completar Foundational.
3. Completar US1.
4. Validar US1 independentemente.
5. Só então iniciar US2.

### Incremental Delivery

1. Setup + Foundational.
2. US1: explorador remoto.
3. US2: viabilidade estatística.
4. US3: dashboard e filtros.
5. US4: qualidade e relatório acadêmico.
6. Polish e validação final.

## Notes

- [P] indica tarefas em arquivos independentes.
- Todas as tarefas de história possuem labels [US1]-[US4].
- Os campos do modelo lógico são citados pelas tarefas de implementação por meio
  de [data-model.md](./data-model.md).
- Nenhuma tarefa implementa GTO ou comparação GTO versus Field.
