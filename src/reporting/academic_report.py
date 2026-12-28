def generate_academic_report(
    sample_description: str,
    observations: list[str],
    missing: list[str],
    limitations: list[str],
) -> str:
    lines = [
        "# Relatorio Academico - Fase 1",
        "",
        "## Amostra",
        sample_description,
        "",
        "## Observacoes",
        *[f"- {item}" for item in observations],
        "",
        "## Ausencias",
        *[f"- {item}" for item in missing],
        "",
        "## Limitacoes",
        *[f"- {item}" for item in limitations],
    ]
    return "\n".join(lines)
