# A 1xn linear chocolate bar is eaten from the left end, taking a bite size of 1 or more squares.
# Write a recursive python function ways(n) that returns the total number of ways to eat the chocolate bar,
# then prove that ∀n >= 1, there are 2^(n-1) ways
def ways(n: int) -> int:
    total = 1
    for bite in range(1, n):
        total += ways(n - bite)
    return total

# Splitting piles. A pile of n stones is split into two non-empty piles, scoring a*b points for piles
# of a and b stones. Keep splitting until every pile has one stone. Prove the total score is n(n-1) / 2,
# whatever splits you choose.

# Show that every integer n >= 1 is a sum of distinct powers of 2.
# Hint: take the largest power of 2 that is >= n. How big can the remainder be?

# If to_binary(n) returns str(n) if n < 2 and to_binary(n // 2) + str(n % 2) otherwise.
# Prove: for every n >= 0 the result is a string of 0s and 1s whose value is n in binary.

# Cost of power(x, n) from the previous slides. Prove that for every n >= 1 it makes at most 2(floor(log_2(n)) + 1) multiplications
# Hint: the recursive call is on n // 2.