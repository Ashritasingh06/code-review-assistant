import subprocess
import tempfile
import os

def analyze_code(code):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as f:
        f.write(code.encode())
        temp_file = f.name

    try:
        result = subprocess.run(
            ["pylint", temp_file],
            capture_output=True,
            text=True
        )
        return result.stdout
    finally:
        os.remove(temp_file)
