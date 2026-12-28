def insert_provenance_sql(provenance_id: str, sample_id: str, source: str) -> str:
    return (
        "INSERT INTO proveniencia "
        "(proveniencia_id, amostra_id, fonte, filtros_json, data_acesso) "
        f"VALUES ('{provenance_id}', '{sample_id}', '{source}', '{{}}', CURRENT_TIMESTAMP);"
    )
