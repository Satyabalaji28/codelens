def analyze_complexity(code: str):
    complexity = 1

    keywords = [
        "if",
        "for",
        "while",
        "elif",
        "except",
    ]

    for keyword in keywords:
        complexity += code.count(keyword)

    return {
        "complexity": complexity,
        "maintainability":
            "HIGH"
            if complexity < 5
            else "MEDIUM"
    }