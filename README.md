# Poker GTO & Field Research Lab

Aplicacao Python da Fase 1 para explorar remotamente o dataset
`takara-ai/poker_hands`, criar amostras reproduziveis e apresentar um HUD
descritivo de cash games.

## Execucao

```powershell
uv sync --extra dev
uv run streamlit run src\interface\app.py
```

Execute os comandos na raiz do projeto e abra o endereço informado pelo
Streamlit. Na página, selecione **Consultar metadados e splits**, escolha o
split e clique em **Carregar lote remoto**. São consultados até 100 registros
por vez, sem baixar o dataset completo.

O lote sequencial é apenas exploratório: não é uma amostra aleatória,
estratificada ou persistida. A revisão exibida é a informada pelo catálogo e
não está vinculada pelo Dataset Viewer ao lote consultado. Os gráficos descrevem
os registros brutos, sem identificá-los como cash game. O HUD, seus filtros e
as métricas pré-flop permanecem indisponíveis até que modalidade, posições,
sequências e denominadores sejam validados.

## Testes

```powershell
uv run pytest
```

## Escopo

Esta entrega nao implementa GTO nem comparacao GTO versus Field.
