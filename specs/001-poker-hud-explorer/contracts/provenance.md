# Contratos de Proveniência e Amostra

## Proveniência

```json
{
  "fonte": "takara-ai/poker_hands",
  "plataforma": "Hugging Face",
  "versao": null,
  "licenca": null,
  "split": null,
  "data_acesso": "2026-12-23",
  "filtros": {},
  "semente": null,
  "configuracao_hash": null
}
```

Campos nulos ou estados explícitos não podem ser substituídos por valores
inventados.

## Amostra reproduzível

```json
{
  "amostra_id": "string",
  "estratos": ["fonte", "variante"],
  "tamanho_solicitado": 1000,
  "tamanho_observado": 0,
  "semente": 0,
  "configuracao": {},
  "proveniencia": {}
}
```

A amostra inicial usa lotes de até 100 registros. O tamanho solicitado deve ser
registrado sem inventar volume observado.
