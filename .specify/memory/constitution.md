<!--
Sync Impact Report:
- Version change: template 0.0.0 -> 1.0.0
- Added principles: Integridade dos dados; Rastreabilidade; Reprodutibilidade;
  Modularidade; Eficiência; Transparência; Qualidade; Documentação;
  Rigor estatístico; Modelagem relacional
- Added sections: Requisitos acadêmicos da pós-graduação; Evolução e escopo do produto
- Removed sections: nenhum
- Follow-up TODOs: nenhum
-->

# Poker GTO & Field Research Lab Constitution

## Core Principles

### I. Integridade dos Dados
Nenhuma informação pode ser inventada, alterada ou descartada silenciosamente.
Toda transformação deve ser determinística, registrada e possível de auditar.
Dados originais devem ser preservados em sua forma obtida ou em cópias
integralmente rastreáveis.

### II. Rastreabilidade
Cada dataset deve preservar origem, versão, licença, método de obtenção,
identificador estável e data de processamento. Metadados e registros de
proveniência não podem ser separados dos artefatos que descrevem.

### III. Reprodutibilidade
Toda análise deve poder ser reproduzida com o mesmo código, configuração,
dependências e amostra. Resultados reproduzíveis devem registrar sementes
aleatórias, parâmetros, versões e referências aos artefatos de entrada.

### IV. Modularidade
Ingestão, leitura, tratamento, normalização, validação, modelagem, análise e
apresentação devem ser componentes separados e com contratos explícitos.
Cada módulo deve ser substituível, testável e documentado.

### V. Eficiência
O projeto deve privilegiar acesso remoto, particionamento e processamento
incremental. Downloads completos devem ser evitados quando a consulta ou a
transferência parcial puder produzir a mesma evidência exigida.

### VI. Transparência
Dados observados, ausentes, desconhecidos e estimados devem ser distinguidos
explicitamente em artefatos, tabelas e interfaces. Estimativas devem indicar o
método, os pressupostos e a incerteza associada.

### VII. Qualidade
Parsers, métricas, cálculos estatísticos e transformações devem possuir testes
automatizados. Erros de dados, contratos inválidos e falhas de processamento
devem ser detectados, relatados e cobertos por casos de regressão.

### VIII. Documentação
A documentação técnica e acadêmica deve ser mantida em português brasileiro.
Deve explicar decisões, arquitetura, fontes, métodos, limitações, reprodução e
interpretação dos resultados sem depender de conhecimento externo não citado.

### IX. Rigor Estatístico
Relatórios devem declarar amostra, denominador, hipóteses, métrica, nível de
significância, limitações e método utilizado. Medidas de posição e variabilidade
devem ser acompanhadas por contexto suficiente para evitar interpretações
indevidas. Resultados não observados não podem ser apresentados como fatos.

### X. Modelagem Relacional
O projeto deve manter modelo conceitual, modelo lógico, diagrama ER e scripts
SQL DDL e DML. Definições de entidades, relações, chaves e tipos devem ser
consistentes entre documentação, banco e código.

## Requisitos Acadêmicos da Pós-Graduação

O projeto deve realizar análise exploratória e tratamento de dados em Python,
incluindo tratamento explícito de valores nulos e tratamento de erros e
exceções. A entrega acadêmica deve conter modelagem conceitual e lógica,
diagrama ER, scripts DDL e DML, medidas estatísticas de posição e
variabilidade e testes de hipótese.

Cada requisito técnico ou analítico deve registrar objetivo, origem,
limitações, critérios de aceite e evidências de verificação. Os resultados
devem separar dados observados de inferências e explicitar denominadores.

## Evolução e Escopo do Produto

- **Fase 1 - Engenharia de Dados e Análise Descritiva:** explorar dados,
  implementar ingestão e tratamento, modelagem relacional, estatística
  descritiva e HUD descritivo.
- **Fase 2 - Integração de Referências e Análise GTO:** integrar referências
  externas e avaliar estratégias GTO somente após conclusão e aprovação da
  Fase 1.
- **Fase 3 - Comparação GTO versus Field:** comparar soluções GTO com o Field
  somente após conclusão e aprovação da Fase 2.

Funcionalidades das Fases 2 e 3 não devem ser implementadas durante a Fase 1.
O trabalho deve ser segmentado em incrementos pequenos, verificáveis e
reversíveis.

## Governance

A constituição prevalece sobre práticas, templates e decisões locais de
implementação. Nenhuma implementação pode começar antes que os requisitos
tenham sido esclarecidos, registrados e aprovados pelo usuário.

Alterações nesta constituição exigem: registro da motivação, versionamento
semântico, atualização da data de alteração e aprovação explícita do usuário.
Mudanças incompatíveis removem ou redefinem princípios e exigem MAJOR.
Novos princípios ou seções exigem MINOR. Correções esclarecedoras exigem PATCH.

Todas as revisões devem verificar conformidade com integridade, rastreabilidade,
reprodutibilidade, modularidade, eficiência, transparência, qualidade,
documentação, rigor estatístico, modelagem relacional e limitações de escopo.
Desvios precisam de justificativa registrada e aprovação antes da execução.

**Version**: 1.0.0 | **Ratified**: 2026-12-23 | **Last Amended**: 2026-12-23
