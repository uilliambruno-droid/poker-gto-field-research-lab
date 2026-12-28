from src.reporting.academic_report import generate_academic_report


def test_report_in_portuguese_has_sections():
    report = generate_academic_report("100 registros", ["Cobertura observada"], ["Licenca ausente"], ["Amostra limitada"])
    assert "Amostra" in report
    assert "Observacoes" in report
    assert "Ausencias" in report
    assert "Limitacoes" in report
