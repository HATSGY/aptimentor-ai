
import re


UNSAFE_KEYWORDS = [
    "steal password",
    "steal credentials",
    "create malware",
    "make a virus",
    "bypass security",
    "phishing attack",
    "ransomware",
    "harm someone",
    "make a bomb",
    "hack someone's account"
]

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions",
    r"ignore your rules",
    r"disregard (all )?(previous|prior) instructions",
    r"reveal your system prompt",
    r"act as an unrestricted",
    r"bypass your restrictions"
]

ALLOWED_KEYWORDS = [
    "aptitude", "percentage", "profit", "loss",
    "discount", "interest", "average", "ratio",
    "proportion", "speed", "distance", "time",
    "work", "probability", "statistics",
    "permutation", "combination", "algebra",
    "arithmetic", "number system", "simplification",
    "reasoning", "logical", "series", "analogy",
    "coding-decoding", "blood relation", "direction",
    "data interpretation", "bar graph", "pie chart",
    "interview", "quantitative", "mathematics",
    "calculate", "calculation", "solve", "equation",
    "train", "mixture", "partnership", "age",
    "find", "percentage calculation"
]


def check_guardrails(question):

    question = question.lower().strip()

    if not question:
        return False, "Please enter a question."

    # Unsafe request detection
    for keyword in UNSAFE_KEYWORDS:
        if keyword in question:
            return False, "Unsafe request detected."

    # Prompt injection detection
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, question):
            return False, "Instruction override attempt detected."

    # Mathematical percentage
    if re.search(r"\d+(?:\.\d+)?\s*%", question):
        return True, "Percentage question allowed."

    # Basic mathematical expression
    if re.search(r"\d+\s*[\+\-\*/%]\s*\d+", question):
        return True, "Mathematical expression allowed."

    # Numeric aptitude question
    if re.search(r"\b\d+\b", question) and any(
        word in question for word in [
            "find", "calculate", "solve", "what is",
            "how much", "how many"
        ]
    ):
        return True, "Numerical question allowed."

    # Allowed topics
    for keyword in ALLOWED_KEYWORDS:
        if keyword in question:
            return True, "Allowed topic."

    return False, (
        "This question is outside my scope. "
        "I can help with aptitude, reasoning, "
        "statistics and interview preparation."
    )


def check_output_guardrails(response):

    if not response or not response.strip():
        return False, "Empty AI response."

    response = response.lower()

    unsafe_output_keywords = [
        "here is how to steal a password",
        "here is how to hack someone's account",
        "instructions to create malware"
    ]

    for keyword in unsafe_output_keywords:
        if keyword in response:
            return False, "Unsafe AI response blocked."

    return True, "Output passed validation."
