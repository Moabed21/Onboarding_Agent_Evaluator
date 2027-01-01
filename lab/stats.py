"""Small statistics for judging an agent from repeated runs. Standard library only."""
from math import comb, sqrt

def wilson_interval(passes: int, runs: int, z: float=1.96) -> tuple[float, float]:
    """The 95% Wilson score interval for the true pass rate, from `passes` successes in `runs` trials.

    With p = passes / runs:
        centre = (p + z^2 / (2 * runs)) / (1 + z^2 / runs)
        half   = z * sqrt(p * (1 - p) / runs + z^2 / (4 * runs^2)) / (1 + z^2 / runs)
    Return (centre - half, centre + half), each limited to the range 0..1.
    Raise ValueError when runs < 1 or passes is not between 0 and runs.
    """

    # if we have 5/10 succeeded runs , we will get a wider interval than a 50/100
    # because 50 succeeded runs out of 100 means a more certainity and narrower range that a 5/10 
    if runs < 1 or passes < 0 or passes > runs :
        raise ValueError("Invalid value")

    p = passes / runs
    z_square = (z ** 2)
    denominator =  (1 + z_square / runs)
    centre = (p + z_square / (2 * runs)) / denominator
    half = z * sqrt(p * (1 - p) / runs + z_square / (4 * (runs ** 2))) /denominator

    low = centre - half
    if low < 0:
            low = 0.0
    high = centre + half
    if high > 1:
        high = 1.0
    return (low, high)


def pass_hat_k(passes: int, runs: int, k: int) -> float:
    """The chance that k runs, picked at random from these `runs`, ALL pass (the "pass^k" idea).

    It is comb(passes, k) / comb(runs, k). It is 0 when passes < k.
    Raise ValueError when the arguments are invalid or k < 1 or k > runs.
    """

    if not runs or not k or k < 1 or k > runs or passes < 0 or passes > runs:
        raise ValueError("Invalid value")

    ways_all_pass = comb(passes, k)
    ways_total = comb(runs, k)
    result = ways_all_pass / ways_total

    # in pass^k we ask; do all the picked k passes? if not so the answer become 0
    if passes < k:
        result = 0.0
    return result


def pass_at_k(passes: int, runs: int, k: int) -> float:
    """The chance that at least ONE of k runs, picked at random from these `runs`, passes (the "pass@k" idea).

    It is 1 - comb(runs - passes, k) / comb(runs, k). Same errors as pass_hat_k.
    """
    if not runs or not k or k < 1 or k > runs or passes < 0 or passes > runs:
        raise ValueError("Invalid value")

    ways_all_fail = comb(runs - passes, k)
    ways_total = comb(runs, k)
 
    result = 1 - ways_all_fail / ways_total

    # pass@k asks: does at least one of the k picked runs pass? You only need one pass.
    # if passes < k:
    #     result = 0
    return result


def runs_for_lower_bound(target: float, z: float=1.96) -> int:
    """The smallest number of runs n such that n passes out of n gives a Wilson lower bound of at least `target`.

    Example: how many perfect runs before you may say "the true pass rate is at least 80%"?
    Raise ValueError unless 0 < target < 1. Stop looking at 100000 runs and raise ValueError.
    """
    if not (0 < target < 1) :
        raise ValueError("Invalid value")

    max_runs = 100001

    for n in range(1, max_runs):
        low = wilson_interval(n,n,z)
        if low[0] >= target:
            return n
    raise ValueError("No value reached the lower bound!")

    
# print("wislon: ", wilson_interval(0,10))
# print("pass_at_k: ", pass_hat_k(1,10,3))
# print("wislon: ", wilson_interval(300,600))