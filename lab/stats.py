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
    raise NotImplementedError('write wilson: the docstring is the specification')

def pass_hat_k(passes: int, runs: int, k: int) -> float:
    """The chance that k runs, picked at random from these `runs`, ALL pass (the "pass^k" idea).

    It is comb(passes, k) / comb(runs, k). It is 0 when passes < k.
    Raise ValueError when the arguments are invalid or k < 1 or k > runs.
    """     
    raise NotImplementedError('write pass_hat_k: the docstring is the specification')

def pass_at_k(passes: int, runs: int, k: int) -> float:
    """The chance that at least ONE of k runs, picked at random from these `runs`, passes (the "pass@k" idea).

    It is 1 - comb(runs - passes, k) / comb(runs, k). Same errors as pass_hat_k.
    """
    raise NotImplementedError('write pass_at_k: the docstring is the specification')

def runs_for_lower_bound(target: float, z: float=1.96) -> int:
    """The smallest number of runs n such that n passes out of n gives a Wilson lower bound of at least `target`.

    Example: how many perfect runs before you may say "the true pass rate is at least 80%"?
    Raise ValueError unless 0 < target < 1. Stop looking at 100000 runs and raise ValueError.
    """
    raise NotImplementedError('write runs_for_lower_bound: the docstring is the specification')
