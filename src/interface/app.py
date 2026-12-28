import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import plotly.express as px
import streamlit as st

# Streamlit executa este arquivo como script, sem incluir a raiz do projeto.
project_root = str(Path(__file__).resolve().parents[2])
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.dataset_connection.viewer_api import ViewerApi, ViewerApiError
from src.poker_metrics.preflop_metrics import METRICS


st.set_page_config(page_title="Poker GTO & Field Research Lab", layout="wide")
st.title("Poker GTO & Field Research Lab")
st.caption("Fase 1 — explorador remoto e diagnóstico descritivo")

api = ViewerApi()
st.write(f"Dataset: `{api.config.dataset_id}`")
st.info(
    "Consulte o catálogo e carregue um lote de até 100 registros. "
    "O lote é sequencial, não é uma amostra aleatória ou representativa."
)

if st.button("1. Consultar metadados e splits"):
    try:
        metadata = api.metadata()
        splits_result = api.splits()
        splits = splits_result.data.get("splits")
        if not isinstance(splits, list) or not all(
            isinstance(item, dict)
            and isinstance(item.get("config"), str)
            and isinstance(item.get("split"), str)
            for item in splits
        ):
            raise ViewerApiError("A lista de splits recebida é inválida.")
        st.session_state["explorer_catalog"] = {
            "metadata": metadata.data,
            "metadata_url": metadata.source_url,
            "splits": splits,
            "splits_url": splits_result.source_url,
            "pending": splits_result.data.get("pending", []),
            "failed": splits_result.data.get("failed", []),
        }
    except ViewerApiError as exc:
        st.error(str(exc))

catalog = st.session_state.get("explorer_catalog")
if catalog:
    metadata = catalog["metadata"]
    card = metadata.get("cardData")
    if not isinstance(card, dict):
        card = {}
    st.subheader("Metadados")
    st.write({
        "Fonte": catalog["metadata_url"],
        "Revisão informada no catálogo": metadata.get("sha") or "Não informada",
        "Licença": card.get("license") or "Não identificada",
        "Splits": catalog["splits"],
    })
    st.caption(
        "A revisão é a informada pelo catálogo no momento da consulta; "
        "o Dataset Viewer não garante que o lote abaixo corresponda a ela."
    )
    if catalog["pending"] or catalog["failed"]:
        st.warning("Há splits pendentes ou com falha no Dataset Viewer.")
        st.json({"pendentes": catalog["pending"], "falhas": catalog["failed"]})
    with st.expander("Schema informado pelo catálogo"):
        dataset_info = card.get("dataset_info")
        if isinstance(dataset_info, dict) and dataset_info.get("features"):
            st.json(dataset_info["features"])
        else:
            st.info("Schema não informado no catálogo.")

    if catalog["splits"]:
        choice = st.selectbox(
            "Configuração e split",
            options=range(len(catalog["splits"])),
            format_func=lambda i: (
                f'{catalog["splits"][i]["config"]} / {catalog["splits"][i]["split"]}'
            ),
        )
        offset = st.number_input("Registro inicial (offset)", min_value=0, value=0, step=1)
        limit = min(api.config.batch_limit, 100)
        if limit < 1:
            st.error("POKER_BATCH_LIMIT deve ser maior que zero.")
        else:
            length = st.number_input(
                "Registros por lote", min_value=1, max_value=limit,
                value=min(10, limit), step=1,
            )
            if st.button("2. Carregar lote remoto"):
                selected = catalog["splits"][choice]
                try:
                    result = api.first_rows(
                        split=selected["split"], config_name=selected["config"],
                        offset=int(offset), length=int(length),
                    )
                    st.session_state["explorer_batch"] = {
                        "data": result.data,
                        "source_url": result.source_url,
                        "dataset": api.config.dataset_id,
                        "config": selected["config"],
                        "split": selected["split"],
                        "offset": int(offset),
                        "requested": int(length),
                        "captured_at": datetime.now(timezone.utc).isoformat(),
                    }
                except (ViewerApiError, ValueError) as exc:
                    st.error(str(exc))
    else:
        st.warning("Nenhum split disponível foi informado pelo Dataset Viewer.")

batch = st.session_state.get("explorer_batch")
if batch:
    rows = batch["data"]["rows"]
    records = [item["row"] for item in rows]
    st.subheader("Lote exploratório")
    st.write({
        "Dataset": batch["dataset"], "Configuração": batch["config"],
        "Split": batch["split"], "Offset": batch["offset"],
        "Solicitados": batch["requested"], "Recebidos": len(rows),
        "Consultado em UTC": batch["captured_at"], "Consulta": batch["source_url"],
    })
    st.caption(
        "Registros brutos, sem classificação de cash game. "
        "Este lote não é uma amostra estratificada e não fica salvo após a sessão."
    )
    if not rows:
        st.info("A consulta não retornou registros para este offset.")
    else:
        truncated = [
            {"row_idx": item["row_idx"], "campos": item["truncated_cells"]}
            for item in rows if item["truncated_cells"]
        ]
        if truncated:
            st.warning("O Dataset Viewer informou células truncadas; consulte os detalhes.")
            st.json(truncated)
        table = []
        for item in rows:
            displayed = {"row_idx": item["row_idx"]}
            displayed.update({
                key: json.dumps(value, ensure_ascii=False) if isinstance(value, (list, dict)) else value
                for key, value in item["row"].items()
            })
            table.append(displayed)
        st.dataframe(table, hide_index=True)
        with st.expander("Registros originais em JSON"):
            st.json(rows)
        with st.expander("Schema retornado pelo Dataset Viewer"):
            st.json(batch["data"].get("features", "Não informado"))

        st.subheader("Valores observados no lote")
        for field, label in (("variant", "Variantes"), ("source_type", "Tipos de fonte")):
            counts = Counter(
                json.dumps(record[field], ensure_ascii=False)
                for record in records if field in record and record[field] is not None
            )
            if counts:
                st.plotly_chart(
                    px.bar(x=list(counts), y=list(counts.values()), labels={"x": label, "y": "Registros"}),
                    key=f"distribution_{field}",
                )
            else:
                st.info(f"{label}: nenhum valor informado no lote.")

        fields = sorted({field for record in records for field in record})
        st.subheader("Qualidade dos campos no lote")
        st.dataframe([
            {
                "Campo": field,
                "Ausente": sum(field not in record for record in records),
                "Nulo": sum(field in record and record[field] is None for record in records),
                "Vazio": sum(
                    field in record and (record[field] == "" or record[field] == [])
                    for record in records
                ),
            }
            for field in fields
        ], hide_index=True)
        st.caption("Nenhum registro é descartado nesta visualização.")

st.subheader("HUD pré-flop")
st.warning(
    "Indisponível: a identificação de cash game, posições, sequências e oportunidades "
    "ainda não foi validada. Filtros de HUD e stack efetivo também não estão disponíveis."
)
st.write(", ".join(METRICS) + ": sem denominadores validados.")
