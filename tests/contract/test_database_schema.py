from src.modeling.database import connect, execute_ddl


def test_ddl_creates_relational_tables(tmp_path):
    connection = connect(str(tmp_path / "test.duckdb"))
    execute_ddl(connection, "specs/001-poker-hud-explorer/contracts/ddl.sql")
    tables = connection.execute("SHOW TABLES").fetchall()
    names = {row[0] for row in tables}
    assert {"dataset", "mao", "acao", "amostra", "metrica_resultado"} <= names
