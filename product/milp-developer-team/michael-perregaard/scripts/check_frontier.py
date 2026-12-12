"""Check an exact disjoint frontier on restart. Original three-binary fixture."""

from collections import Counter
from dataclasses import dataclass, replace
from itertools import product


@dataclass(frozen=True)
class Unit:
    key: str
    prefix: str


@dataclass(frozen=True)
class Snapshot:
    workers: tuple[tuple[Unit, ...], ...]
    witness: str
    cutoff: int


def work(snapshot: Snapshot) -> tuple[Unit, ...]:
    return tuple(unit for queue in snapshot.workers for unit in queue)


def repartition(snapshot: Snapshot, count: int) -> Snapshot:
    if count < 1:
        raise ValueError("need at least one worker")
    units = work(snapshot)
    return replace(snapshot, workers=tuple(units[i::count] for i in range(count)))


# Minimize 4*x + 2*y + z subject to 4*x + 2*y + z >= 3 over binary x,y,z.
POINTS = tuple("".join(bits) for bits in product("01", repeat=3))


def check(before: Snapshot, after: Snapshot) -> None:
    """Check a paused transfer with no intervening branching or incumbent updates."""
    for snapshot in (before, after):
        if (snapshot.witness not in POINTS
                or int(snapshot.witness, 2) != snapshot.cutoff or snapshot.cutoff < 3):
            raise ValueError("invalid incumbent")
        if len({unit.key for unit in work(snapshot)}) != len(work(snapshot)):
            raise ValueError("duplicate")
        if any(unit.prefix not in ("00", "01", "10", "11") for unit in work(snapshot)):
            raise ValueError("wrong domain")
    if (before.witness, before.cutoff) != (after.witness, after.cutoff):
        raise ValueError("incumbent changed during pause")
    if {unit.key for unit in work(before)} != {unit.key for unit in work(after)}:
        raise ValueError("missing")
    if set(work(before)) != set(work(after)):
        raise ValueError("wrong domain")
    for snapshot in (before, after):
        visits = Counter(point for unit in work(snapshot)
                         for point in POINTS if point.startswith(unit.prefix))
        if visits != Counter(POINTS):
            raise ValueError("frontier does not partition this fixture")


def unchecked_result(snapshot: Snapshot) -> int:
    """Return the best feasible cost reachable by the surviving workers."""
    costs = [int(point, 2) for point in POINTS if int(point, 2) >= 3
             and any(point.startswith(unit.prefix) for unit in work(snapshot))]
    return min([snapshot.cutoff, *costs])


def main() -> None:
    a, b, c, d = (Unit(str(i), domain) for i, domain in enumerate(("00", "01", "10", "11")))
    initial = Snapshot(((a, b), (c, d)), "100", 4)
    restored = repartition(initial, 3)
    check(initial, restored)
    lost = replace(restored, workers=((a, d), (), (c,)))
    cases = {
        "missing": lost,
        "duplicate": replace(restored, workers=((a, d), (a,), (c,))),
        "wrong domain": replace(restored, workers=((a, d), (replace(b, prefix="00"),), (c,))),
        "invalid incumbent": replace(restored, witness="010", cutoff=2),
    }
    for expected, altered in cases.items():
        try:
            check(initial, altered)
        except ValueError as error:
            if str(error) != expected:
                raise
        else:
            raise AssertionError(f"missed {expected}")
    optimum = unchecked_result(restored)
    bad = unchecked_result(lost)
    if (optimum, bad) != (3, 4):
        raise AssertionError((optimum, bad))
    print(f"frontier 2 -> 3 workers | incumbent {initial.cutoff} | optimum {optimum}")
    print(f"missing subtree {b.prefix} | unchecked result {bad} | lost witness {optimum:03b}")
    print("caught: " + ", ".join(cases))


if __name__ == "__main__":
    main()
