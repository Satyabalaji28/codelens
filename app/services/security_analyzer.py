SECURITY_PATTERNS = [
    ("SQL Injection", "SELECT * FROM"),
    ("Command Injection", "os.system"),
    ("Hardcoded Secret", "password="),
    ("Eval Usage", "eval("),
]


def analyze_security(code: str):
    findings = []

    for issue, pattern in SECURITY_PATTERNS:
        if pattern in code:
            findings.append(
                {
                    "severity": "HIGH",
                    "issue": issue,
                }
            )

    return findings