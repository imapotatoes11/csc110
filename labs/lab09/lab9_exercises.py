"""CSC110 Lab 9: Exercises (Recursion Practice)

Complete the TODOs in order. Discussion and proof-writing prompts belong here,
as well as in the lab handout.

WARNING: Do not modify the comments or variable names in this file.
"""

# ROLE INITIALISATION: Partner A starts as the Driver for Exercise 1, and Partner B starts as the Navigator.
# =============================================================================
# Q1: Tracing recursive code by hand
# =============================================================================
# Before running anything, trace mystery(6) and mystery(5) by hand.
# For EACH input, record:
#   1. The argument passed to each call, in order.
#   2. Which branch runs at each call.
#   3. The return value of each call as the recursion unwinds.
#   4. The final output.


def mystery(n: int) -> int:
    """Return a value computed by following a parity-dependent recursion.
    DO NOT EDIT THIS FUNCTION!
    """
    if n <= 1:
        return n
    elif n % 2 == 0:
        return n + mystery(n // 2)
    else:
        return mystery(n - 1) + 2

# : Write your hand-traces here as comments.
# mystery(6):
#   1. n = 6
#   2. elif n % 2 == 0
#   3. return 6 + mystery(3)
#   mystery(3)
#     1. n = 3
#     2/3. return mystery(2) + 2
#     mystery(2)
#       1. n = 2
#       2. elif n % 2 == 0
#       3. return 2 + mystery(1)
#       mystery(1)
#         1. n = 1
#         2. if n <= 1
#         3. return 1
#       4. 2 + 1 = 3
#     4. 3 + 2 = 5
#   6 + 5 = 11
#   4. mystery(6) -> 11
# ---
# mystery(5):
#   1. n = 5
#   2. else
#   3. return mystery(4) + 2
#   mystery(4):
#     1. n = 4
#     2. elif n % 2 == 0
#     3. return 2 + mystery(2)
#     mystery(2)
#       1. n = 2
#       2. elif n % 2 == 0
#       3. return 2 + mystery(1)
#       mystery(1)
#         1. n = 1
#         2. if n <= 1
#         3. return 1
#       4. 2 + 1 = 3
#     4. 2 + 3 = 5
#   4. 5 + 2 = 7
#   mystery(5) -> 7
#

# Discussion: Why do the recursive calls eventually reach the base case?
# Calls to mystery are reduced in value for each succeeding call, converging to a single base case, n <= 1.

# DRIVER SWITCH: Partner B becomes the Driver for Exercise 2, and Partner A becomes the Navigator.
# =============================================================================
# Q2: Recursive list processing -- remove every occurrence
# =============================================================================
# Implement remove_all(items, target), returning a NEW list with every
# occurrence of target removed. Use recursion and slicing only.
# Do not use loops, list comprehensions, or list methods that search/remove.

def remove_all(items: list, target) -> list:
    """Return a new list containing items except every occurrence of target.

    >>> remove_all([2, 1, 2, 3], 2)
    [1, 3]
    >>> remove_all([], 4)
    []
    >>> remove_all([1, 1, 1], 1)
    []
    """
    # : Implement remove_all recursively.
    if not items: return []
    if items[0] == target:
        return remove_all(items[1:], target)
    return [items[0]] + remove_all(items[1:], target)

# : In comments, describe the base case and the two recursive-case options.
# base case: items is empty
# recursive case 1: first element of items is the target
# recursive case 2: first elements of items is NOT the target

# Discussion: Why must the recursive call use a smaller list?
# In order for the recursion to converge (to prevent an infinite loop), the recursive call must \
# work towards the base case, which is an empty list.

# DRIVER SWITCH: Partner A becomes the Driver for Exercise 3, and Partner B becomes the Navigator. 
# =============================================================================
# Q3: A recursively defined function
# =============================================================================
# Recursive definition:
#   f(0) = 1
#   f(n) = f(n - 1) + 2, for n >= 1

def f(n: int) -> int:
    # : Implement f(n) recursively.
    if n == 0: return 1
    elif n >= 1: return f(n - 1) + 2
    pass

# : Predict outputs before running the file.
# | n | Predicted output | Actual output |
# |---|------------------|--------------|
# | 0 |        1          |      1        |
# | 1 |        3          |      3        |
# | 2 |        5          |      5        |
# | 4 |        9          |      9        |
# | 5 |        11          |     11         |

# : Complete the proof outline in comments.
# Claim: f(n) == 2*n + 1 for every integer n >= 0.
# 1. Base case: verify the claim at n = 0.
# when n = 0, f(n) returns 1, thus f(n) == 2*(0) + 1 == 1.
# 2. Inductive hypothesis: assume f(k) == 2*k + 1 for an arbitrary k >= 0.
# 3. Inductive step: use f(k+1) = f(k) + 2 and the hypothesis to show
#    f(k+1) == 2*(k+1) + 1.
#    we know f(k) == 2*k + 1, so we have f(k + 1) = f(k) + 2 = 2*k + 1 + 2 = 2*(k + 1) + 1.
# 4. Conclusion: explain why the base case and step prove the claim for all n.
# We have n=0, and we have k -> k + 1, so we can chain the implications to conclude k=0 -> 0 + 1 = 1 -> 1 + 1 = 2 -> 2 + 1 = 3...

# Discussion: Where does the recursive definition appear in the proof?
# The recursive definition appears in step 3, where we show f(k+1) = f(k) + 2.

# DRIVER SWITCH: Partner B becomes the Driver for Exercise 4, and Partner A becomes the Navigator.
# =============================================================================
# Q4: Recursive case analysis -- a take-away game
# =============================================================================
# A pile contains n stones. Players take turns removing 1, 2, or 3 stones.
# Whoever takes the last stone wins (meaning a player loses if there are 0 stones left to take on their turn).
# Claim: Assuming both players play optimally, the player to move loses
# exactly when n is divisible by 4. Equivalently, a position is losing for
# the player to move if and only if n % 4 == 0.

# : Write a strong-induction proof outline in comments. The outline is provided below.
# You may fill in the outline, or write a proof from scratch below the outline.
#
# 1. Define a predicate P(n) as follows: Let P(n) be the claim that, with n stones remaining, the player to move loses under optimal play if and only if n % 4 == 0.
# 2. **Base case:** Verify P(0).
# The player loses when P(0) (there are 0 stones).
# 3. **Strong induction hypothesis:** To prove P(k+1), assume P(j) holds for every integer j from 0 through k.
# 4. **Induction step:** Set n=k+1 and consider both possibilities:
#   - If n is a positive multiple of 4, show how every legal move leaves a smaller nonnegative number that is not divisible by 4. Use the contrapositive of the induction hypothesis to classify each resulting position. Explain what this implies for the player who started at n.
#   - If n is not divisible by 4, let r=n % 4, so r in {1,2,3}. State what happens when you remove r stones. Use the induction hypothesis to classify that position and explain why this move gives the player a win.
#   Explain why the two cases show that P(k+1) holds (i.e how this proves both directions of the iff statement).
#
#  case 1: n ≡ 0 (mod 4)
#    since n > 0, we have n >= 4. for every legal move removing i ∈ {1,2,3} stones,
#      n - i ≡ -i ≢ 0 (mod 4)
#    since 0 <= n - i <= k, by the contrapositive of the induction hypothesis, we have n-i is a winning position for the opponent.
#    Thus, since every move gives the opponent a winning position, n is a losing position.
#  case 2: n ≢ 0 (mod 4)
#    let r = n mod 4, where r ∈ {1,2,3}. removing r stones is a legal move, and n - r ≡ 0 (mod 4).
#    since 0 <= n - r <= k, by the induction hypothesis, n - r is a losing position for the opponent
#    thus, a player can force a win by removing r stones. thus, n is a winning position.
#  put together, we have n is a losing position iff n is divisible by 4. thus, we have proven P(K+1)
#
#
# 5. **Conclusion:** Since the base case holds and the induction step proves P(k+1) from all earlier cases, conclude that P(n) holds for every integer n >= 0.
# By principle of induction, since the base case holds and we have shown the induction step, we have proven the P(n) holds for every integer n >= 0

# Discussion: What is the difference between describing a strategy and
# proving that the strategy always works?
# A description of a strategy is a conjecture. We don't know for sure that the strategy works or not for ALL cases.
# In a proof, we show that a strategy is ALWAYS optimal and non-strategy decisions are not optimal.



# DRIVER SWITCH: Partner A starts as the Driver for Exercise 5, and Partner B starts as the Navigator.
# Switch roles once more halfway through Exercise 5 (after writing the function/before starting the proof).
# =============================================================================
# Q5: Multiple recursive calls -- tile arrangements
# =============================================================================
# Count ordered arrangements of tiles of length 2 and 3 that exactly fill a
# strip of length n >= 0. Order matters: [2, 3] and [3, 2] are different.
# Implement these cases:
#   - n == 0: return 1
#   - n < 0: return 0
#   - otherwise: return count_tilings(n - 2) + count_tilings(n - 3)
# : Fill in the strong-induction proof outline after implementing the code.

def count_tilings(n: int) -> int:
    """Count ordered arrangements of length-2 and length-3 tiles filling n."""
    # : Implement count_tilings recursively.
    if n == 0:
        return 1
    elif n < 0:
        return 0
    else:
        return count_tilings(n - 2) + count_tilings(n - 3)


# : Predict the outputs before running the file.
# | n | Predicted output | Actual output |
# |---|------------------|--------------|
# | 0 |      1            |      1        |
# | 2 |      1            |      1        |
# | 3 |      1            |      1        |
# | 5 |      2            |      2        |
# | 7 |      3            |      3        |

# DRIVER SWITCH: Partner B becomes the Driver for the rest of Exercise 5. Partner A becomes the Navigator.

# : Strong-induction proof outline (comments):
#   1. State what count_tilings(n) returns for n >= 0.
#   for n >= 0, count_tilings(n) returns count_tilings(n - 2) + count_tilings(n - 3)
#   2. Base cases: check n = 0 and n = 1.
#   for n = 0, there is only one way to fill it -> zero tiles, so count_tilings(0) = 1
#   for n = 1, there is no way to fill it using tiles of width 2 or 3, so count_tilings(1) = 0
#   3. Strong induction hypothesis: assume the claim for every integer
#      from 0 through k, for some integer k >= 1.
#   4. For n = k + 1, split arrangements by first tile length 2 or 3.
#      Explain the recursive calls and overshoot cases.
#   We define a 2-tile to be a tile of length 2, and a 3-tile to be a tile of length 3.
#   we know that k can be filled with arrangements of 2-tiles or 3-tiles.
#   Case 1: there are all 2-tiles.
#     then, we can replace one 2-tile with a 3-tile, thus adding 1 to the overall length, satisfying n = k + 1
#   Case 2: there are all 3-tiles.
#     then, we can replace one 3-tile with two 2-tiles, thus adding 1 to the overall length, satisfying n = k + 1
#   case 3: there are at least one 2-tile and 3-tile
#     then, we can follow the steps of either case 1 or 2 to fill a strip satisfying n = k + 1
#   5. Explain why the cases are disjoint and cover every valid arrangement.
#   Since there has to be at least a single tile, and tiles can only be 2 or 3, the set \
#   {2-tiles only, 3-tiles only, mix of both} covers all valid arrangements.
#   arrangements with a mix of both cannot be 2-tiles only or 3-tiles only since there are 2-tiles AND 3-tiles.
#     - thus, the cases are disjoint.

# Discussion: Why is assuming the claim for every smaller input useful here?
# Assuming the claim for every smaller input effectively memoizes the earlier cases, so we don't have to prove every preceeding arrangement in every case for n = k + 1
 
# BEFORE YOU SUBMIT:
# Check that `lab9_exercises.py` runs without errors.
# Complete the code, prediction tables, discussion prompts, and proof comments.
# Make sure both partners can explain the base case and recursive step for each recursive function and the strategy in Exercise 4.
# Submit the entire lab file through Quercus according to your TA's instructions. Each student should submit the complete file (the student who is signed into the shared decive should email the file to their partner).
# Complete the pair evaluation and satisfaction survey as instructed by your TA.

# =============================================================================
# Quick checks -- run this file to inspect your results
# =============================================================================
# Keep calls inside this guard so importing this module for tests does not
# execute test calls or prevent individual functions from being graded.
if __name__ == "__main__":
    q1_case_1 = mystery(6)
    q1_case_2 = mystery(5)
    q2_case_1 = remove_all([2, 1, 2, 3, 2], 2)
    q2_case_2 = remove_all([], 7)
    q2_case_3 = remove_all(["a", "b", "a", "c"], "a")
    q2_case_4 = remove_all([4, 4, 4], 4)
    q3_case_1 = f(0)
    q3_case_2 = f(1)
    q3_case_3 = f(2)
    q3_case_4 = f(4)
    q3_case_5 = f(5)
    q5_case_1 = count_tilings(0)
    q5_case_2 = count_tilings(2)
    q5_case_3 = count_tilings(3)
    q5_case_4 = count_tilings(5)
    q5_case_5 = count_tilings(7)
    print("Q1 mystery(6):", q1_case_1)
    print("Q1 mystery(5):", q1_case_2)
    print("Q2:", q2_case_1, q2_case_2, q2_case_3, q2_case_4)
    print("Q3:", q3_case_1, q3_case_2, q3_case_3, q3_case_4, q3_case_5)
    print("Q5:", q5_case_1, q5_case_2, q5_case_3, q5_case_4, q5_case_5)
