from src.modeling.dml_writer import insert_provenance_sql


def test_dml_inserts_provenance():
    sql = insert_provenance_sql("p1", "a1", "takara-ai/poker_hands")
    assert "INSERT INTO proveniencia" in sql
