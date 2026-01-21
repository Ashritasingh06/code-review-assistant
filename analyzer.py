import subprocess
import tempfile
import os

def analyze_code(code):
    with tempfile.NamedTemporaryFile(delete=False, suffix='.py') as temp:
        temp.write(code.encode('utf-8'))
        temp_path = temp.name

    result = subprocess.run(
        ['pylint', temp_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    os.remove(temp_path)
    return result.stdout

# This function runs pylint on user-provided code
# It creates a temporary file and analyzes it
def analyze_code(code):
    ...
