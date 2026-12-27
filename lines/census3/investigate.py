import math

def sieve(n):
    b = bytearray(b'\x01') * (n + 1)
    b[0] = b[1] = 0
    i = 2
    while i * i <= n:
        if b[i]:
            b[i*i::i] = b'\x00' * (((n - i*i)//i) + 1)
        i += 1
    return b

def peaks_of(s):
    n = len(s)
    if n < 4:
        return []
    out = []
    g_prev = s[1] - s[0]
    for i in range(1, n - 2):
        g_cur = s[i + 1] - s[i]
        g_next = s[i + 2] - s[i + 1]
        if g_cur > g_prev and g_next < g_cur:
            out.append(s[i])
        g_prev = g_cur
    return out

def chain_of(S, max_t):
    sizes = []
    for t in range(max_t + 1):
        n = len(S)
        step = peaks_of(S)
        m = len(step)
        sizes.append(n)
        if not (n > 0 and n <= 5*m and 5*m <= 2*n):
            return sizes + [m], t
        S = step
    return sizes, None

N = 43346
ip = sieve(N)
half = N // 2
print("N =", N, " half =", half, " isprime(half) =", ip[half], " half odd =", bool(half & 1))

# correct full set
small = [p for p in range(3, half, 2) if ip[p] and ip[N-p]]
correct_full = small + ([half] if (half & 1) and ip[half] else []) + [N-p for p in reversed(small)]
# buggy (auditor census.py)
buggy_full = small + [N-p for p in reversed(small)]

print("correct n =", len(correct_full), " buggy n =", len(buggy_full))

T = (1 + math.log2(N)) / 5.0
max_t = math.ceil(T) - 1
print("T =", T, " max_t =", max_t)

for name, full in (("correct", correct_full), ("buggy", buggy_full)):
    sizes, ft = chain_of(full, max_t)
    print(f"{name}: chain sizes={sizes} fail_t={ft}")

# also verify a few more N where N/2 is prime to count discrepancies
# count in [31625,70000] how many N have N/2 prime and differ
def is_prime_simple(x):
    if x < 2: return False
    i = 2
    while i*i <= x:
        if x % i == 0: return False
        i += 1
    return True

# quick check: 21673
print("21673 prime (trial):", is_prime_simple(21673))
print("21673 % small primes:", [p for p in range(2,150) if 21673 % p == 0])
