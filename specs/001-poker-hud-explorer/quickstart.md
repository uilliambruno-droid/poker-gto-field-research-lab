# Guia de Validação da Fase 1

Este guia descreve como validar o plano e a entrega sem implementar recursos
futuros de GTO.

## Pré-requisitos

- Python 3.11 ou superior.
- Ambiente virtual isolado.
- Acesso HTTP à Hugging Face.
- DuckDB, Polars, Pydantic, Streamlit, Plotly e Pytest.

## Validações obrigatórias

1. Consultar metadados e schema sem baixar o dataset completo.
2. Solicitar lotes de no máximo 100 registros.
3. Registrar versão conhecida ou estado desconhecido.
4. Criar uma amostra estratificada por fonte e variante.
5. Reutilizar a mesma semente e configuração e obter contagens iguais.
6. Confirmar que registros de torneio não entram no conjunto cash game.
7. Confirmar que cada métrica mostra amostra, oportunidades e exclusões.
8. Confirmar que métrica não disponível apresenta estado sem valor percentual.
9. Testar stack efetivo com big blind observado e com dados ausentes.
10. Confirmar que stack efetivo aceita valores superiores a 100 BB.
11. Confirmar que nulos, desconhecidos e incompatíveis são separados.
12. Validar DDL e DML em uma base DuckDB vazia.
13. Validar medidas de posição e variabilidade em uma amostra fixa.
14. Executar testes de hipótese somente com hipóteses aprovadas e documentadas.
15. Gerar relatório acadêmico em português brasileiro.

## Comandos planejados

```text
python -m pytest tests/unit
python -m pytest tests/contract
python -m pytest tests/integration
streamlit run src/interface/app.py
```

Os nomes exatos serão confirmados na fase de tarefas.

## Critérios de aprovação

- nenhum descarte silencioso;
- nenhuma métrica com denominador ambíguo apresentada como determinada;
- proveniência completa ou campos explicitamente desconhecidos;
- amostra reproduzível por semente e configuração;
- dashboard por posição funcional;
- relatório em português brasileiro;
- nenhum fluxo de GTO ou GTO versus Field.
