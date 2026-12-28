import subprocess
import sys
from pathlib import Path


def test_streamlit_app_starts_without_project_on_pythonpath(tmp_path):
    app_path = Path(__file__).resolve().parents[2] / "src" / "interface" / "app.py"
    script = """
import sys
from streamlit.testing.v1 import AppTest

app = AppTest.from_file(sys.argv[1]).run(timeout=30)
assert not app.exception, [exception.message for exception in app.exception]
assert app.title[0].value == "Poker GTO & Field Research Lab"
"""
    result = subprocess.run(
        [sys.executable, "-I", "-c", script, str(app_path)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr
