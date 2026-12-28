from pathlib import Path
import duckdb


def connect(database_path: str = "data/poker_lab.duckdb") -> duckdb.DuckDBPyConnection:
    Path(database_path).parent.mkdir(parents=True, exist_ok=True)
    return duckdb.connect(database_path)


def execute_ddl(connection: duckdb.DuckDBPyConnection, ddl_path: str) -> None:
    ddl = Path(ddl_path).read_text(encoding="utf-8")
    for statement in ddl.split(";"):
        statement = statement.strip()
        if statement:
            connection.execute(statement)
