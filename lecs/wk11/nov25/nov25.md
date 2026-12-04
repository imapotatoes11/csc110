
Claim: ∃k ∈ ℕ: n! > 2^n for every integer n >= k.

base case (n=4): 4! = 24 > 16 = 2^4

Inductive step: let k >= 4 and assume P(k): k! > 2^k

Show: (k+1)^! > 2^k + 1
(k + 1)! = (k+1) * k! > (k+1) * 2^k >= 2*2^k = 2^k + 1

using the hypothesis, then k + 1 >= 5 >= 2. □

---

P(n): sum_evens(n) = n/2 * (n/2 + 1). We prove P(n) for every EVEN n >= 0

Base case (n=0): sum_evens(0) = 0 = 0 - 1

Inductive step: let k >= 0 be EVEN and assume P(k): sum_evens(k) = (k/2)(k/2 + 1).

Show: P(k + 2). ... The next even number is k + 2, not k + 1

sum_evens(k + 2) = sum_evens(k) + (k + 2)
                 = (k/2)(k/2 + 1) + (k + 2)         [by I.H.]
                 = (k/2)(k/2 + 1) + 2(k/2 + 1)
                 = (k/2 + 1)(k/2 + 2)
                 = ((k + 2)/2)((k + 2)/2 + 1)
