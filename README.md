[![make.fun bounty](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Panmeii/makefun-tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Panmeii/makefun-tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

# makefun-tiny-lis

An entry for the make.fun bounty **[Tiny LIS: Shortest Python Subsequence Solver Wins](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)**: the shortest Python program that prints the length of the longest strictly increasing subsequence per test case.

## Run it

`main.py` reads the test cases from `/input/<id>.in` and writes the answers to `/output/<id>.out`. It uses `bisect` on the patience-sorting tails — O(N log N), strictly increasing (equal values never both count).

MIT licensed — see `LICENSE`.
