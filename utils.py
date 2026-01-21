def extract_score(output):
    for line in output.splitlines():
        if 'rated at' in line:
            return line.split('rated at')[1].split('/')[0].strip()
    return 'N/A'

def categorize_issues(output):
    errors, warnings, conventions = [], [], []

    for line in output.splitlines():
        if ': E' in line:
            errors.append(line)
        elif ': W' in line:
            warnings.append(line)
        elif ': C' in line:
            conventions.append(line)

    return errors, warnings, conventions

# Extracts pylint score from output
def extract_score(output):
    ...

# Categorizes pylint messages into errors, warnings, conventions
def categorize_issues(output):
    ...
