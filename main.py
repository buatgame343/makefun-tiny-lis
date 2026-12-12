#!/usr/bin/env python3
# Patience sorting with parent pointers reconstructs one optimal answer.
"""Tiny LIS solver: longest increasing subsequence in O(n log n).

Input (stdin): integers separated by whitespace; a leading count n
is accepted when it matches the number of remaining values.
Use --nondecreasing for a non-decreasing subsequence.
Output: length on line 1, one optimal subsequence on line 2.
"""
import sys
from bisect import bisect_left, bisect_right


def solve() -> None:
    nums = list(map(int, sys.stdin.buffer.read().split()))
    if len(nums) >= 2 and nums[0] == len(nums) - 1:
        nums = nums[1:]
    if not nums:
        print(0)
        return
    pick = bisect_right if "--nondecreasing" in sys.argv else bisect_left
    tails = []          # smallest possible tail of a subsequence of each length
    tail_idx = []       # index in nums of that tail
    prev = [-1] * len(nums)
    for i, x in enumerate(nums):
        pos = pick(tails, x)
        if pos == len(tails):
            tails.append(x)
            tail_idx.append(i)
        else:
            tails[pos] = x
            tail_idx[pos] = i
        prev[i] = tail_idx[pos - 1] if pos > 0 else -1
    seq = []
    cur = tail_idx[-1]
    while cur != -1:
        seq.append(nums[cur])
        cur = prev[cur]
    seq.reverse()
    print(len(seq))
    print(" ".join(map(str, seq)))


if __name__ == "__main__":
    solve()
