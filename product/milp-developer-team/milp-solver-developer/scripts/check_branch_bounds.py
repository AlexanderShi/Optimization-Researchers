"""Small two-way branching regression for minimization, exact integer costs.

Each dual value is for the trial's own column space. There is no independent
pricing certificate or infeasibility proof. See references/diagnosis.md.
"""
import argparse
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Trial:
    score: int
    dual: int
    certified: bool
    all_columns: bool
    failed: bool = False


def schedule(parent, best, trials):
    """Provide a subtree bound and live (direction, priority, lower bound) entries."""
    if len(trials) != 2:
        raise ValueError("expected two complementary child probes")
    bounds = []
    queue = []
    for direction, trial in enumerate(trials):
        bound = parent
        if not trial.failed and trial.certified and trial.all_columns:
            bound = max(parent, trial.dual)
        bounds.append(bound)
        if bound < best:
            priority = parent if trial.failed else trial.score
            queue.append((direction, priority, bound))
    # Include both directions, even if an incumbent cut one of them off.
    return min(bounds), sorted(queue, key=lambda entry: entry[1])


def replay():
    # Each list contains all feasible integer objective values of that child.
    completions = [[11, 13], [5, 14]]
    parent, incumbent = 3, 11
    trials = [Trial(11, 11, True, True), Trial(14, 14, True, False)]
    true_optimum = min(min(side) for side in completions)
    # Negative control. The partial second probe saw only cost 14.
    wrong = max(parent, min(t.score for t in trials))
    lost = [i for i, t in enumerate(trials)
            if max(wrong, t.dual) >= incumbent > min(completions[i])]
    bound, live = schedule(parent, incumbent, trials)
    result = min([incumbent] + [min(completions[i]) for i, _, _ in live])
    if (lost != [1] or wrong != incumbent or result != true_optimum
            or (bound, live) != (3, [(1, 14, 3)])):
        raise ValueError("the negative control or the repair failed")
    print(f"Wrong bound {wrong} loses direction {lost[0]} and returns {incumbent}.")
    print(f"Repaired bound {bound}, live {live}, optimum {result}.")


def sweep():
    """Verify the interface on a finite grid, including failed and one-sided probes."""
    trials = [Trial(score, dual, valid, full, failure)
              for score, dual in product((-6, 0, 4, 15), (-9, 2, 5, 15))
              for valid, full, failure in product((False, True), repeat=3)]
    checks = 0
    for pair in product(trials, repeat=2):
        for floor, cutoff in ((-5, 0), (0, 8), (4, 5), (5, 5), (7, 18)):
            published, queue = schedule(floor, cutoff, pair)
            live = {i: (rank, b) for i, rank, b in queue}
            order = [(rank, i) for i, rank, _ in queue]
            if len(live) != len(queue) or live.keys() - {0, 1} or order != sorted(order):
                raise ValueError("duplicate, unknown or out-of-order direction")
            # Try to refute the published bound or pruning decision using the
            # lowest cost permitted by the evidence for each direction.
            attainable = [floor, floor]
            for i, t in enumerate(pair):
                if (t.failed, t.certified, t.all_columns) == (False, True, True):
                    attainable[i] = max(floor, t.dual)
                if i not in live:
                    if attainable[i] < cutoff:
                        raise ValueError(f"lost improving direction {i} in {pair}")
                    continue
                rank, b = live[i]
                if b >= cutoff or b != attainable[i] or rank != (floor if t.failed else t.score):
                    raise ValueError(f"wrong priority or bound in {queue} for {pair}")
            if published != min(attainable):
                raise ValueError(f"wrong subtree bound for {pair}, parent {floor}, cutoff {cutoff}")
            checks += 1
    print(f"Checked {checks} probe combinations, including stable priority ties.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sweep", action="store_true", help="also check the finite input grid")
    args = parser.parse_args()
    replay()
    if args.sweep:
        sweep()
