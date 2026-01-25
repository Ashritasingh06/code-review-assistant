import re

def extract_score(output):
    match = re.search(r'(\d+(\.\d+)?)/10', output)
    if match:
        return float(match.group(1))
    return 0.0


def categorize_issues(output):
    errors = []
    warnings = []
    conventions = []

    for line in output.splitlines():
        if ": error" in line.lower():
            errors.append(line)
        elif ": warning" in line.lower():
            warnings.append(line)
        elif ": convention" in line.lower():
            conventions.append(line)

    return errors, warnings, conventions


