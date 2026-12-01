def palindrome_partitioner(s: str) -> int:
    """Your original solution, unchanged."""
    if len(s) <= 1:
        return 0

    if s == s[::-1]:
        return 0

    cuts = len(s) - 1

    for i in range(1, len(s) + 1):
        part = s[:i]

        if part == part[::-1]:
            remaining = s[i:]

            cuts = min(cuts, 1 + palindrome_partitioner(remaining))

    return cuts


print(palindrome_partitioner("aab"))  # Expected: 1
print(palindrome_partitioner("aba"))  # Expected: 0
print(palindrome_partitioner("abc"))  # Expected: 2


