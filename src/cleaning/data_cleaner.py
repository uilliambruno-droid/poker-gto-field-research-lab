def classify_value(value):
    if value is None:
        return "NULO", None
    if isinstance(value, str) and not value.strip():
        return "DESCONHECIDO", None
    return "OBSERVADO", value
