# Feature Specification: Explorador Remoto e HUD Descritivo de Poker

**Feature Branch**: `[001-poker-hud-explorer]`

**Created**: `2026-12-23`

**Status**: Draft

**Input**: User description: "Primeira fase da plataforma Poker GTO & Field Research Lab: explorar remotamente o dataset takara-ai/poker_hands da Hugging Face, produzir amostras reproduzíveis e apresentar um HUD descritivo da Fase 1."

## Clarifications

### Session 2026-12-23

- Q: Qual será o foco visual principal da página inicial do HUD na Fase 1? → A: Dashboard de estatísticas por posição.
- Q: Quais modalidades o projeto deve estudar primeiro na Fase 1? → A: Apenas cash games.
- Q: Quais métricas pré-flop devem entrar no primeiro HUD descritivo? → A: RFI, VPIP, PFR, limp, 3-Bet e Fold to 3-Bet.
- Q: Como o stack efetivo deve ser calculado no primeiro modelo? → A: Menor stack relevante no momento da primeira decisão da mão, expresso em big blinds.
- Q: Como a amostra inicial reproduzível deve ser formada? → A: Amostra estratificada por fonte e variante, selecionada de forma aleatória e reproduzível.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Explorar o Dataset Remotamente (Priority: P1)

Como pesquisador ou estudante de Engenharia de Dados, quero consultar metadados,
schema, splits e pequenos lotes do dataset público antes de importar dados para
entender a estrutura, cobertura e qualidade das mãos.

**Why this priority**: A exploração segura e incremental é a base necessária para
avaliar a viabilidade técnica e estatística da pesquisa.

**Independent Test**: Pode ser validada obtendo e revisando metadados, schema e
amostras pequenas sem baixar o conjunto completo.

**Acceptance Scenarios**:

1. **Given** acesso ao catálogo público do dataset, **When** o pesquisador solicita
   metadados, **Then** a origem, licença, versão disponível, splits e schema devem
   ser apresentados ou sua ausência deve ser identificada.
2. **Given** metadados disponíveis, **When** o pesquisador solicita uma amostra
   pequena, **Then** até 100 registros devem ser recuperados em um único lote,
   preservando identificadores e campos originais.
3. **Given** a tentativa de consultar dados maiores, **When** o conjunto completo
   não é necessário, **Then** a interface deve recomendar ou aplicar consulta
   incremental em vez de transferência integral.

---

### User Story 2 - Avaliar a Viabilidade Estatística (Priority: P1)

Como pesquisador, quero verificar quais atributos permitem reconstruir posições,
participação, modalidade, stacks e ações pré-flop para saber quais métricas podem
ser calculadas sem inferência indevida.

**Why this priority**: Sem denominadores e oportunidades identificáveis, métricas
como VPIP, PFR e 3-Bet podem produzir resultados inválidos.

**Independent Test**: Pode ser validada por meio de um diagnóstico de cobertura
que analise os campos necessários em uma amostra reproduzível.

**Acceptance Scenarios**:

1. **Given** uma amostra reproduzível, **When** o pesquisador verifica um atributo,
   **Then** o sistema deve informar cobertura observada, ausências e valores
   desconhecidos.
2. **Given** uma sequência pré-flop completa para uma mão, **When** o sistema
   avalia a oportunidade de RFI, VPIP, PFR, limp, 3-Bet ou Fold to 3-Bet,
   **Then** a métrica deve ser calculada somente quando a oportunidade e o
   denominador forem inequívocos.
3. **Given** campos insuficientes para uma métrica, **When** o pesquisador solicita
   o cálculo, **Then** o sistema deve mostrar que a métrica não é disponível e
   explicar quais dados estão ausentes.

---

### User Story 3 - Filtrar e Consultar o HUD Descritivo (Priority: P2)

Como usuário da plataforma, quero aplicar filtros por variante, número de
jogadores, posição, fonte, blinds e stack efetivo para comparar estatísticas
descritivas relevantes em uma página inicial organizada como dashboard por posição.

**Why this priority**: Os filtros transformam dados brutos em uma visão útil para
análise acadêmica e pesquisa aplicada.

**Independent Test**: Pode ser validada comparando contagens e resultados antes e
depois da aplicação de cada filtro em uma amostra fixa.

**Acceptance Scenarios**:

1. **Given** uma amostra com variantes identificadas, **When** o usuário seleciona
   uma variante, **Then** indicadores, oportunidades e gráficos devem usar apenas
   registros compatíveis.
2. **Given** um filtro de posição, **When** o usuário escolhe uma posição,
   **Then** estatísticas por posição devem apresentar amostra e denominador
   correspondentes.
3. **Given** um stack efetivo configurável, **When** o usuário altera o limite,
   **Then** a seleção deve aceitar qualquer valor positivo informado e não impor
   limite fixo de 100 BB.
4. **Given** filtros cuja combinação não possui registros, **When** o usuário
   aplica a combinação, **Then** o sistema deve mostrar uma amostra vazia sem
   inventar zero ou outra estatística.

---

### User Story 4 - Avaliar Qualidade e Produzir Evidência Acadêmica (Priority: P2)

Como estudante ou orientador, quero visualizar indicadores de qualidade e exportar
ou revisar um relatório em português brasileiro que registra o que é observado,
ausente ou estimado.

**Why this priority**: Transparência e rastreabilidade são requisitos constitucionais
e fundamentais para uso acadêmico.

**Independent Test**: Pode ser validada verificando que relatório e indicadores
contêm origem, amostra, denominadores, ausências e limitações.

**Acceptance Scenarios**:

1. **Given** dados processados, **When** o usuário abre a seção de qualidade,
   **Then** a página deve mostrar quantidade de registros, nulos, campos
   desconhecidos, registros descartados e motivo de cada descarte.
2. **Given** uma análise concluída, **When** o usuário gera o relatório,
   **Then** o relatório em português brasileiro deve separar observações,
   inferências, ausências e limitações.
3. **Given** uma amostra registrada, **When** o usuário a reutiliza,
   **Then** a mesma configuração e amostra devem produzir os mesmos resultados
   estatísticos e diagnóstico de qualidade.

---

### Edge Cases

- O dataset não possui licença explícita ou identificável: a origem deve ser
  apresentada, mas a licença deve permanecer como "não identificada".
- Metadados ou schema não estão disponíveis: a aplicação deve indicar
  indisponibilidade em vez de presumir estrutura.
- Campos necessários existem em formatos incompatíveis: o diagnóstico deve
  registrar a incompatibilidade e não reinterpretá-los silenciosamente.
- Valores nulos, vazios ou desconhecidos aparecem em filtros:
  devem ser distinguidos e não confundidos.
- Uma sequência de ações pré-flop está incompleta: nenhuma métrica dependente
  dela deve ser calculada.
- Uma combinação de filtros não possui oportunidades:
  oportunidades e amostra devem ser exibidas como zero apenas quando ambas forem
  observadas; caso contrário, o sistema deve mostrar "não disponível".
- Falha temporária ou indisponibilidade da fonte remota:
  mostrar o erro e preservar a última amostra reproduzível já registrada.
- Dados conflitantes sobre modalidade ou formato:
  não inferir automaticamente; registrar incerteza para revisão.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: O sistema DEVE conectar-se ao dataset público
  `takara-ai/poker_hands` na Hugging Face e apresentar sua fonte.
- **FR-002**: O sistema DEVE recuperar metadados, identificador de versão, licença
  conhecida, schema e lista de splits antes de uma consulta estatística ampla.
- **FR-003**: O sistema DEVE limitar consultas iniciais a pequenos lotes e permitir
  avaliação por streaming ou leitura remota incremental.
- **FR-004**: O sistema DEVE permitir a criação de amostras locais reproduzíveis
  por identificação estável, filtros, configuração e sementes aleatórias.
- **FR-004-A**: A amostra inicial DEVE ser estratificada por fonte e variante,
  usando seleção aleatória reproduzível dentro de cada estrato disponível.
- **FR-005**: O sistema NÃO DEVE baixar o dataset completo por padrão.
- **FR-006**: O sistema DEVE registrar proveniência de toda amostra: fonte,
  versão, licença conhecida, filtros, data de captura e configuração.
- **FR-007**: O sistema DEVE investigar e representar a cobertura das variantes,
  número de jogadores, assentos, blinds, antes, stacks, ações e fontes presentes.
- **FR-008**: O sistema DEVE avaliar a possibilidade de reconstruir posição,
  jogadores ativos, modalidade inequívoca de cash game, stack inicial, stack efetivo
  e sequências completas de ações pré-flop em mãos elegíveis.
- **FR-009**: O sistema NÃO DEVE realizar inferências não sustentadas por dados
  observados quando modalidade, posição ou sequência estiverem ambíguas.
- **FR-010**: O sistema DEVE oferecer filtros por variante, número de jogadores,
  posição, fonte, blinds e valor configurável de stack efetivo.
- **FR-011**: O sistema NÃO DEVE limitar o filtro de stack efetivo a 100 BB.
- **FR-011-A**: O sistema DEVE calcular o stack efetivo como o menor stack
  relevante no momento da primeira decisão da mão e expressar o resultado em
  big blinds. O cálculo é registrado como não disponível quando os stacks,
  os jogadores envolvidos ou o valor do big blind não forem observáveis.
- **FR-012**: O sistema DEVE calcular RFI, VPIP, PFR, frequência de limp, 3-Bet e
  Fold to 3-Bet somente com oportunidades e denominadores identificáveis.
- **FR-012-A**: Essas seis métricas são parte do escopo da primeira entrega;
  nenhuma delas pode ser exibida como determinada quando a oportunidade, o
  denominador ou a sequência pré-flop não puder ser validada.
- **FR-013**: O sistema DEVE mostrar quantidade de oportunidades, tamanho da
  amostra e quantidade de registros excluídos junto de cada métrica.
- **FR-014**: O sistema DEVE apresentar indicadores gerais, estatísticas por
  posição, distribuição de stacks, gráficos interativos e indicadores de qualidade.
- **FR-015**: O sistema DEVE apresentar medidas de posição e variabilidade
  relevantes a cada distribuição estatística investigada.
- **FR-016**: O sistema DEVE registrar valores nulos, erros de leitura e exceções
  sem interromper silenciosamente o diagnóstico da amostra.
- **FR-017**: O sistema DEVE manter modelo conceitual, modelo lógico, diagrama
  Entidade-Relacionamento e artefatos acadêmicos de DDL e DML.
- **FR-018**: O sistema DEVE realizar análise exploratória em Python e produzir
  diagnóstico estatístico com hipóteses, amostra, denominadores e limitações.
- **FR-018-A**: Nenhum teste de hipótese pode ser executado sem hipótese H0,
  hipótese alternativa, nível de significância, amostra, denominador e limitações
  registrados e aprovados pelo usuário. A aprovação deve ficar registrada em
  documentação rastreável antes do início do teste.
- **FR-019**: O sistema DEVE produzir relatório acadêmico em português brasileiro
  sobre viabilidade técnica e estatística.
- **FR-020**: O sistema NÃO DEVE implementar GTO, comparação GTO versus Field ou
  funcionalidades pertencentes às Fases 2 e 3.
- **FR-021**: O sistema DEVE identificar dados observados, ausentes, desconhecidos
  e estimados de forma separada.
- **FR-022**: O sistema DEVE permitir que uma amostra reproduzível seja reutilizada
  para verificar as mesmas métricas e indicadores de qualidade.

### Key Entities *(include if feature involves data)*

- **Dataset**: coleção remota identificada por origem, versão, licença conhecida,
  schema e splits.
- **Registro de Mão**: conteúdo original observado de uma mão, suas ações,
  participantes e metadados relacionados.
- **Jogador**: participante associado a uma mão, assento e posição quando
  observáveis.
- **Ação Pré-flop**: evento sequencial atribuído a um jogador e a uma etapa da mão.
- **Amostra Reproduzível**: seleção local identificável por fonte, versão,
  filtros, registro de captura e configuração aleatória.
- **Métrica Descritiva**: indicador, denominador, oportunidade, amostra,
  resultado e condição de disponibilidade.
- **Diagnóstico de Qualidade**: registros totais, nulos, desconhecidos, descartados
  e motivos documentados.
- **Relatório Acadêmico**: síntese técnica e estatística em português brasileiro,
  incluindo limitações e evidências.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: O pesquisador consegue visualizar metadados e schema do dataset
  público sem transferir o conjunto completo em até 3 minutos.
- **SC-002**: 100% das consultas exploratórias iniciais devolvem no máximo 100
  registros por lote.
- **SC-003**: 100% das amostras reproduzíveis registram fonte, versão conhecida,
  licença conhecida ou status desconhecido, filtros e configuração.
- **SC-004**: Nenhuma métrica com denominador ou oportunidade ambígua é exibida
  como resultado determinado.
- **SC-005**: Pelo menos 95% das combinações válidas de filtros usadas em testes
  apresentam valores consistentes com a amostra selecionada.
- **SC-006**: Os filtros de stack efetivo aceitam valores superiores a 100 BB,
  incluindo valores informados pelo usuário sem limite fixo arbitrário.
- **SC-007**: O relatório distingue observações, ausências, estimativas e
  inferências em todas as conclusões de viabilidade.
- **SC-008**: Uma amostra fixa pode ser reutilizada por outro usuário no projeto
  e produzir as mesmas contagens e indicadores.
- **SC-009**: Toda métrica de HUD mostra quantidade de oportunidades e tamanho
  da amostra, ou uma indicação inequívoca de não disponibilidade.
- **SC-010**: A primeira entrega inclui explorador remoto, diagnóstico de qualidade,
  viabilidade técnica, viabilidade estatística e relatório acadêmico em português.

## Assumptions

- O dataset inicial continua publicamente acessível e apresenta metadados suficientes
  para avaliação durante a primeira entrega.
- O usuário inicial é um pesquisador ou estudante com conhecimento básico de poker
  e estatística descritiva.
- A Fase 1 limita a análise descritiva a cash games inequívocamente identificados;
  registros de torneio devem ser excluídos ou marcados como não elegíveis.
- Filtros e amostragem são feitos por registros publicados no dataset; dados externos
  não são combinados nesta fase.
- Uma amostra local pode conter um subconjunto dos dados da fonte, mas o conjunto
  completo não é necessário para a entrega inicial.
- Interfaces de autenticação, contas de usuário e colaboração não são requisitos desta
  fase, salvo indicação posterior.
- GTO e comparação GTO versus Field permanecem fora de escopo até aprovações formais
  posteriores.
- Habilidades existentes de identificar posições e modalidades devem depender da
  informação efetivamente disponível nos dados.
