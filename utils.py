import re

def extract_score(output):
    """
    Extracts pylint score from output text.
    """
    match = re.search(r'Your code has been rated at ([\d\.]+)/10', output)
    if match:
        return float(match.group(1))
    return 0.0


def categorize_issues(output):
    """
    Categorizes pylint messages into errors, warnings, and conventions.
    """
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
