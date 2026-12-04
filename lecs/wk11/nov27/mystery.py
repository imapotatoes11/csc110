def mystery(x: int, n: int) -> int:
    if n == 0: return 1
    half = mystery(x, n // 2)
    if n % 2 == 0:
        return half * half
    return x * half * half

for i in range(10):
    for j in range(10):
        print(f"{i}^{j}={mystery(i,j)}")