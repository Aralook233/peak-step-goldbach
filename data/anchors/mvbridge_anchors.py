import math

def r(N):
    sieve = bytearray([1])*(N+1)
    sieve[0]=sieve[1]=0
    for i in range(2, int(N**0.5)+1):
        if sieve[i]:
            sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    cnt = 0
    for p in range(3, N//2+1):
        if sieve[p] and sieve[N-p]:
            cnt += 1
    return cnt

anchors = [2**16, 2**18, 2**20, 2**22, 2**24, 2**25, 1000000, 1400000, 2800000]
print(f"{'N':>10} {'r(N)':>8} {'log2(N)':>8} {'10*sqrtN':>10} {'5sqrt(2N)':>10} {'C2*N/ln^2':>12} {'0.25*N/ln^2':>12}")
C2 = 0.6601618
for N in anchors:
    rn = r(N)
    ln = math.log(N)
    print(f"{N:>10} {rn:>8} {math.log2(N):>8.2f} {10*math.sqrt(N):>10.1f} {5*math.sqrt(2*N):>10.1f} {C2*N/ln**2:>12.1f} {0.25*N/ln**2:>12.1f}")
