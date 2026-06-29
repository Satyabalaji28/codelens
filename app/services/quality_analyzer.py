def analyze_quality(code: str):
    findings = []

    lines = code.split("\n")

    if len(lines) > 50:
        findings.append(
            {
                "issue": "Large file",
                "severity": "MEDIUM",
            }
        )

    if "print(" in code:
        findings.append(
            {
                "issue": "Debug print statements",
                "severity": "LOW",
            }
        )

    return findings