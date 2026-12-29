"""Explore a fictional inbox of 1,000 messages with exact counts and fractions."""

import argparse
from fractions import Fraction

TOTAL = 1000


def evaluate(actual, tp, fp):
    """Score one inbox. A missing precision means the inbox produced no alerts."""
    if any(type(value) is not int for value in (actual, tp, fp)):
        raise TypeError("Use whole numbers for actual, tp and fp")
    if not (1 <= actual <= 100 and 0 <= tp <= actual and 0 <= fp <= 100):
        raise ValueError("Expected 1 <= actual <= 100, 0 <= tp <= actual, 0 <= fp <= 100")

    fn = actual - tp
    tn = TOTAL - actual - fp
    alerts = tp + fp
    return {
        "tp": tp, "fp": fp, "fn": fn, "tn": tn, "alerts": alerts,
        "accuracy": Fraction(tp + tn, TOTAL),
        "precision": Fraction(tp, alerts) if alerts else None,
        "recall": Fraction(tp, actual),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--actual", type=int, default=1, help="real invitations (1–100)")
    parser.add_argument("--tp", type=int, default=1, help="invitations caught (0–actual)")
    parser.add_argument("--fp", type=int, default=10, help="false alerts (0–100)")
    args = parser.parse_args()
    try:
        result = evaluate(args.actual, args.tp, args.fp)
    except ValueError as error:
        parser.error(str(error))

    print(f"Messages {TOTAL}   Invitations {args.actual}   Alerts {result['alerts']}")
    print("   ".join(f"{k.upper()} {result[k]}" for k in ("tp", "fp", "fn", "tn")))
    for metric in ("accuracy", "precision", "recall"):
        ratio = result[metric]
        text = "undefined (no alerts)" if ratio is None else f"{ratio} ({float(ratio):.1%})"
        print(f"{metric:10} {text}")


if __name__ == "__main__":
    main()
