"""Replay the confined primal integral in R006, Definitions 1–3, from checked events.

Run without arguments for two regression examples. For a custom trace, use
--horizon 10 --reference 1 --importance 0.5 --event 1 2 --event 9 1.
Times and area use seconds. A missing incumbent costs a gap of one.
"""
import argparse
import math


def replay(horizon, reference, importance, events, sense="min"):
    """Return ordinary area, exponentially weighted area, and the no-hit weighted area."""
    if not (0 < horizon < math.inf and math.isfinite(reference) and 0 < importance < 1):
        raise ValueError("require positive finite horizon, finite reference and 0 < importance < 1")
    if sense not in ("min", "max"):
        raise ValueError("expected min or max")
    sign = 1 if sense == "min" else -1
    target = sign * reference
    decay = math.log(importance)
    prev, best, gap = 0.0, math.inf, 1.0
    plain, weighted = [], []

    def charge(end):
        duration = end - prev
        exponent = decay * (duration / horizon)
        # Integrate the exponential exactly, retaining accuracy on tiny intervals.
        scale = math.expm1(exponent) / exponent if exponent else 1.0
        plain.append(gap * duration)
        weighted.append(gap * duration * math.exp(decay * (prev / horizon)) * scale)

    for t, value in events:
        if not (prev <= t <= horizon and math.isfinite(value)):
            raise ValueError("events need ordered times in [0, horizon] and finite values")
        score = sign * value
        if score < target:
            raise ValueError("incumbent beats reference, verify it and rescore every arm")
        if score > best:
            raise ValueError("trajectory worsens, use accepted incumbent events")
        charge(t)
        prev, best = t, score
        if score == target:
            gap = 0.0
        elif target < 0 < score:
            gap = 1.0
        else:
            gap = (score - target) / max(abs(score), abs(target))
    charge(horizon)
    return math.fsum(plain), math.fsum(weighted), horizon * (math.expm1(decay) / decay)


def regression():
    # R006 p. 7 specifies gaps directly. Negative objectives make them exact ratios.
    early = [(1, -900), (10, -990)]
    late = [(1, -900), (120, -990), (1800, -992)]
    a, b = [replay(7200, -1000, 0.5, path) for path in (early, late)]
    if not (a[0] > b[0] and a[1] < b[1]):
        raise AssertionError("expected the two rankings to reverse")
    print(f"early / late    PI {a[0]:.4f} / {b[0]:.4f}    CPI {a[1]:.4f} / {b[1]:.4f}")
    # Editorial example. With alpha=-1 the unit-gap prefix integrates to 1-exp(-1).
    plain, cpi, cap = replay(1, -1, math.exp(-1), [(0, 2), (1, -1)])
    if not (plain == 1 and math.isclose(cpi, 1 - math.exp(-1)) and math.isclose(cpi, cap)):
        raise AssertionError("sign change must preserve the discounted prefix")
    print(f"sign change     PI {plain:.4f}    CPI {cpi:.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--horizon", type=float)
    parser.add_argument("--reference", type=float)
    parser.add_argument("--importance", type=float)
    parser.add_argument("--sense", choices=("min", "max"), default="min")
    parser.add_argument("--event", nargs=2, action="append", type=float, default=[],
                        metavar=("SECONDS", "VALUE"))
    args = parser.parse_args()
    config = (args.horizon, args.reference, args.importance)
    if config == (None, None, None) and not args.event and args.sense == "min":
        regression()
        return
    if None in config:
        parser.error("provide --horizon, --reference and --importance for a custom run")
    try:
        area, weighted, cap = replay(*config, args.event, args.sense)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"PI {area:.10g}    CPI {weighted:.10g}    no-hit CPI {cap:.10g}")


if __name__ == "__main__":
    main()
