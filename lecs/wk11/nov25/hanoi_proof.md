
P(n): for any three pegs, the list hanoi(n, source, target, spare) has exactly 2^n - 1 moves

Base case (n = 0): hanoi(0, ...) is [], which has 0 = 2^0 - 1 moves.

Inductive step: let k >= 0 and *assume*
    *P(k): for any three pegs, the return list for k disks has 2^k - 1 moves.*

**Show: for any trhee pegs, the list for k + 1 disks has 2^(k+1) - 1 moves.**

---
for k + 1 -> k + 1 + k
=> 2^k - 1 + 1 + 2^k - 1
=>2*2^k - 1
=> 2^(k + 1) - 1
---

# prof solution


