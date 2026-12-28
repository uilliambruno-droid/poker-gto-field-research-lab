# Pesquisa Técnica da Fase 1

## 1. Fonte e acesso remoto

**Decision**: usar Hugging Face Dataset Viewer API para metadados, schema,
splits e lotes; avaliar Parquet remoto por DuckDB antes de armazenar captura
local.

**Rationale**: atende acesso remoto incremental e evita download integral. O
schema real deve ser confirmado na amostra.

**Alternatives considered**:

- download integral pela API: rejeitado por custo e princípio de eficiência;
- acesso direto a arquivos sem descobrir schema: rejeitado por falta de
  rastreabilidade;
- hipótese manual do formato de mãos: rejeitada pela constituição.

## 2. Streaming e processamento tabular

**Decision**: Polars em lotes pequenos, com avaliação de Parquet remoto por
DuckDB. A amostra persistida será usada em análises posteriores.

**Rationale**: Polars oferece execução lazy e baixo consumo; DuckDB executa
consultas analíticas próximas aos arquivos Parquet.

**Alternatives considered**:

- Pandas: não necessário inicialmente;
- baixar todos os arquivos: rejeitado;
- processamento em memória sem persistência: rejeitado pela reprodutibilidade.

## 3. Armazenamento

**Decision**: preservar o bruto em Parquet/JSON de proveniência e carregar uma
amostra validada em DuckDB.

**Rationale**: separa evidência original de dados normalizados e permite SQL DDL,
DML e análises reproduzíveis com baixo esforço operacional.

**Alternatives considered**:

- banco externo: não necessário nesta fase;
- somente memória: não atende reprodutibilidade;
- sobrescrever dados brutos: contradiz integridade.

## 4. Validação

**Decision**: Pydantic para contratos de metadados, registros, amostra,
diagnóstico e métricas.

**Rationale**: impede entrada malformada e registra tipos sem dispersar regras
manualmente.

**Alternatives considered**:

- validação manual: rejeitada por duplicação;
- validação somente na interface: insuficiente.

## 5. Interface e gráficos

**Decision**: Streamlit para dashboard por posição e Plotly para gráficos
interativos.

**Rationale**: atende a página web simples, filtros e exploração sem serviços
separados.

**Alternatives considered**:

- frontend/backend separados: desproporcional ao escopo;
- gráficos estáticos: não atendem filtros interativos.

## 6. Estratificação da amostra

**Decision**: estratificar por fonte e variante, com semente registrada e amostra
aleatória reproduzível dentro de cada estrato disponível.

**Rationale**: melhora cobertura e permite repetir o resultado.

**Alternatives considered**:

- primeiros registros: rejeitado por viés;
- aleatória simples: pode sub-representar estratos raros;
- conjunto completo: rejeitado pelo baixo consumo de recursos.

## 7. Modalidade

**Decision**: somente registros inequívocamente identificados como cash game
devem alimentar análises principais. Dados de torneio são excluídos ou marcados.

**Rationale**: evita misturar estruturas sem evidência.

**Alternatives considered**:

- cash e torneios: rejeitado pela decisão da entrevista;
- classificação heurística agressiva: rejeitada por risco de falsos positivos.

## 8. Métricas pré-flop

**Decision**: RFI, VPIP, PFR, limp, 3-Bet e Fold to 3-Bet entram no escopo,
mas com estado explícito de disponibilidade.

**Rationale**: atende a decisão aprovada sem inventar números.

**Alternatives considered**:

- calcular com denominadores inferidos: rejeitado;
- selecionar menos métricas: contradiz a decisão aprovada.

## 9. Stack efetivo

**Decision**: menor stack relevante no momento da primeira decisão, expresso em
big blinds.

**Rationale**: representa a profundidade efetiva observável da disputa.

**Alternatives considered**:

- stack inicial: pode não representar a profundidade na primeira decisão;
- maior stack da mesa: superestima a profundidade;
- bankroll externo: não observado na mão.

## 10. Diagnóstico estatístico

**Decision**: registrar amostra, denominador, nulos, oportunidades, exclusões,
hipóteses e limitações em todos os resultados.

**Rationale**: necessário para rigor estatístico e entrega acadêmica.
