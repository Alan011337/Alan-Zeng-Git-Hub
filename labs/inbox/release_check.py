"""Check a fictional queue of 1,000 emails with 100 invitations."""

from inbox import evaluate


def check(caught, false_alerts):
    result = evaluate(100, caught, false_alerts)
    failures = []
    if result["alerts"] > 100:
        failures.append("review capacity exceeded")
    if result["fn"] > 5:
        failures.append("too many missed invitations")
    return failures


if __name__ == "__main__":
    for name, caught, false_alerts in [("A", 90, 4), ("B", 96, 8), ("Boundary", 95, 5)]:
        reasons = check(caught, false_alerts)
        print(name, ", ".join(reasons) if reasons else "passes both checks")
