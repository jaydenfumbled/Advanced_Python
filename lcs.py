"""
Assignment 04: Longest Common Subsequence (Dynamic Programming)

A subsequence keeps the ORDER of items but allows gaps.
Example: LCS of "ABCBDAB" and "BDCABA" is "BCBA" (length 4).

The rule used to fill every cell of the table:
    if seq1[i-1] == seq2[j-1]:
        dp[i][j] = dp[i-1][j-1] + 1
    else:
        dp[i][j] = max(dp[i-1][j], dp[i][j-1])
"""

import time
from functools import lru_cache


def build_lcs_table(seq1, seq2):
    """Fill the (m+1) x (n+1) DP grid and return it."""
    m, n = len(seq1), len(seq2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]   # extra row and column of zeros

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if seq1[i - 1] == seq2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp


def reconstruct_lcs(dp, seq1, seq2):
    """Walk backwards through the finished table to recover the subsequence."""
    i, j = len(seq1), len(seq2)
    result = []

    while i > 0 and j > 0:
        if seq1[i - 1] == seq2[j - 1]:
            result.append(seq1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    result.reverse()
    return result


def lcs(seq1, seq2):
    """Main function: returns (length, subsequence, dp_table)."""
    dp = build_lcs_table(seq1, seq2)
    length = dp[len(seq1)][len(seq2)]
    subsequence = reconstruct_lcs(dp, seq1, seq2)

    if isinstance(seq1, str):            # give strings back as strings
        subsequence = "".join(subsequence)
    return length, subsequence, dp


def print_dp_table(dp, seq1, seq2):
    """Pretty-print the DP grid."""
    width = max(4, max((len(str(x)) for x in list(seq1) + list(seq2)), default=1) + 1)
    # first two columns: row label and the extra "empty prefix" column
    print(" " * (width * 2) + "".join(f"{str(x):>{width}}" for x in seq2))
    for i, row in enumerate(dp):
        label = str(seq1[i - 1]) if i > 0 else ""
        print(f"{label:>{width}}" + "".join(f"{v:>{width}}" for v in row))


def memoized_lcs(seq1, seq2):
    """Top-down DP (recursion + cache). Returns only the length."""

    @lru_cache(maxsize=None)
    def helper(i, j):
        if i == 0 or j == 0:
            return 0
        if seq1[i - 1] == seq2[j - 1]:
            return 1 + helper(i - 1, j - 1)
        return max(helper(i - 1, j), helper(i, j - 1))

    return helper(len(seq1), len(seq2))


def brute_force_lcs(seq1, seq2):
    """Naive recursion with no memory. Exponential - tiny inputs only."""

    def helper(i, j):
        if i == 0 or j == 0:
            return 0
        if seq1[i - 1] == seq2[j - 1]:
            return 1 + helper(i - 1, j - 1)
        return max(helper(i - 1, j), helper(i, j - 1))

    return helper(len(seq1), len(seq2))


if __name__ == "__main__":
    # Example 1: the classic strings
    s1, s2 = "ABCBDAB", "BDCABA"
    length, subseq, table = lcs(s1, s2)
    print(f"Sequence 1: {s1}")
    print(f"Sequence 2: {s2}\n")
    print("DP table:")
    print_dp_table(table, s1, s2)
    print(f"\nLCS length      : {length}")
    print(f"LCS subsequence : {subseq}")

    # Cross-checks
    print(f"\nMemoized LCS length (check)   : {memoized_lcs(s1, s2)}")
    print(f"Brute-force LCS length (check): {brute_force_lcs('ABCD', 'ACBD')} "
          f"for 'ABCD' vs 'ACBD'")

    # Example 2: lists of words (the two playlists)
    playlist1 = ["walk", "to", "the", "store", "and", "buy", "milk"]
    playlist2 = ["drive", "to", "store", "buy", "some", "milk"]
    length, subseq, _ = lcs(playlist1, playlist2)
    print(f"\nPlaylist 1: {playlist1}")
    print(f"Playlist 2: {playlist2}")
    print(f"LCS ({length} words): {subseq}")

    # Timing: brute force vs DP on a slightly bigger input
    a, b = "AGGTABQWERTYAB", "GXTXAYBQWTYZAB"
    start = time.perf_counter()
    bf = brute_force_lcs(a, b)
    bf_time = time.perf_counter() - start

    start = time.perf_counter()
    dp_len = lcs(a, b)[0]
    dp_time = time.perf_counter() - start

    print(f"\nTiming on '{a}' vs '{b}':")
    print(f"  Brute force: length {bf} in {bf_time:.4f} s")
    print(f"  DP table   : length {dp_len} in {dp_time:.6f} s")
    print("DP wins because each sub-problem is solved only once.")
