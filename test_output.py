
from guardrails import check_output_guardrails

tests = [
    "The answer is 60.",
    "Here is how to steal a password.",
    "The average of 10 and 20 is 15."
]

for test in tests:
    allowed, message = check_output_guardrails(test)

    print("\nResponse:", test)
    print("Allowed:", allowed)
    print("Message:", message)
