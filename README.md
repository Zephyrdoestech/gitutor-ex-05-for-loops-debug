# GITutor Lesson 5 (Debugging): Fix Off-by-One Loop Range and Resetting Accumulator

## Task
Fix `src/sum_inclusive.py` where `range(1, n)` stops before `n` and `total = 0` is accidentally reset inside the loop body.
`sum_inclusive(n)` should return `1 + 2 + ... + n` (and `0` if `n <= 0`).

## Run Tests Locally
```bash
python -m pip install pytest
python -m pytest -q
```
