/* hpe-census3 definitive census (clean C implementation, OpenMP).
 * Convention (FULL symmetric set):
 *   G(N) = odd primes p<N with (N-p) prime, sorted. Includes p=N/2 when N/2 is an odd prime.
 *   gaps g_i = s_{i+1}-s_i ; peaks = { s_i : g_{i-1}<g_i>g_{i+1} } (strict local maxima).
 *   chain S_0=G(N), S_{t+1}=peaks(S_t); valid t: t < (1+log2 N)/5.
 *   round-t ok iff 0<|S_t| and |S_t|<=5|S_{t+1}| and 5|S_{t+1}|<=2|S_t|.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>

typedef struct { int N; int t; int nchain; int chain[16]; } Fail;

static uint8_t *isprime;
static int *primes;
static long long np;
static long long LIMIT;

static void build_sieve(long long limit) {
    isprime = (uint8_t*)malloc((size_t)(limit + 1) * sizeof(uint8_t));
    memset(isprime, 1, (size_t)(limit + 1));
    isprime[0] = isprime[1] = 0;
    for (long long i = 2; i * i <= limit; i++) {
        if (isprime[i]) {
            for (long long j = i * i; j <= limit; j += i) isprime[j] = 0;
        }
    }
    np = 0;
    for (long long i = 3; i < limit; i += 2) if (isprime[i]) np++;
    primes = (int*)malloc((size_t)np * sizeof(int));
    long long idx = 0;
    for (long long i = 3; i < limit; i += 2) if (isprime[i]) primes[idx++] = (int)i;
}

static int compute_peaks(int *S, int n, int *out) {
    if (n < 4) return 0;
    int m = 0;
    int g_prev = S[1] - S[0];
    for (int i = 1; i <= n - 3; i++) {
        int g_cur  = S[i+1] - S[i];
        int g_next = S[i+2] - S[i+1];
        if (g_cur > g_prev && g_next < g_cur) out[m++] = S[i];
        g_prev = g_cur;
    }
    return m;
}

/* returns fail t or -1; writes chain[0..*nchain-1] (sizes S_0..S_{t+1} on failure). */
static int check_N(int N, int *cur, int *nxt, int *chain, int *nchain) {
    int half = N / 2;
    /* binary search: # primes < half */
    long long lo = 0, hi = np;
    while (lo < hi) {
        long long mid = (lo + hi) >> 1;
        if (primes[mid] < half) lo = mid + 1; else hi = mid;
    }
    long long k = lo;
    int A = 0;
    for (long long i = 0; i < k; i++) {
        int p = primes[i];
        if (isprime[N - p]) cur[A++] = p;
    }
    int midflag = ((half & 1) && half >= 3 && isprime[half]) ? 1 : 0;
    int n = 2 * A + midflag;
    int pos = 0;
    for (int i = 0; i < A; i++) nxt[pos++] = cur[i];
    if (midflag) nxt[pos++] = half;
    for (int i = A - 1; i >= 0; i--) nxt[pos++] = N - cur[i];
    int *S = nxt, *Tmp = cur;
    int nn = n;
    int T = (int)ceil((1.0 + log2((double)N)) / 5.0) - 1;
    for (int t = 0; t <= T; t++) {
        int m = compute_peaks(S, nn, Tmp);
        chain[t] = nn;
        if (!(nn > 0 && nn <= 5 * m && 5 * m <= 2 * nn)) {
            chain[t + 1] = m;
            *nchain = t + 2;
            return t;
        }
        int *sw = S; S = Tmp; Tmp = sw;
        nn = m;
    }
    *nchain = T + 1;
    return -1;
}

/* anchor stats: n, m, S=sum A_i A_{i+1}, tie stats, D=max|d| */
static void anchor(int N, int *cur, int *nxt, int *out) {
    int half = N / 2;
    long long lo = 0, hi = np;
    while (lo < hi) { long long mid = (lo+hi)>>1; if (primes[mid] < half) lo = mid+1; else hi = mid; }
    long long k = lo;
    int A = 0;
    for (long long i = 0; i < k; i++) { int p = primes[i]; if (isprime[N-p]) cur[A++] = p; }
    int midflag = ((half & 1) && half >= 3 && isprime[half]) ? 1 : 0;
    int n = 2*A + midflag;
    int pos = 0;
    for (int i = 0; i < A; i++) nxt[pos++] = cur[i];
    if (midflag) nxt[pos++] = half;
    for (int i = A-1; i >= 0; i--) nxt[pos++] = N - cur[i];
    int *S = nxt;
    int m = 0;
    long long Ssum = 0;
    int D = 0;
    int g_prev = S[1] - S[0];
    int prevA = 0; /* A_{i-1} sign of d, for Ssum (A_i A_{i+1}) need A[k] and A[k+1] */
    /* build A array of signs d_i (i=2..n-1) length n-2 */
    int *Aarr = cur; /* reuse cur as sign array */
    int na = 0;
    for (int i = 1; i <= n - 2; i++) {
        int g_cur = S[i+1] - S[i];
        int d = g_cur - g_prev;
        int sgn = (d > 0) ? 1 : ((d < 0) ? -1 : 0);
        Aarr[na++] = sgn;
        if (d < 0) d = -d;
        if (d > D) D = d;
        g_prev = g_cur;
    }
    for (int i = 0; i + 1 < na; i++) Ssum += Aarr[i] * Aarr[i+1];
    /* peaks count via gaps */
    g_prev = S[1] - S[0];
    for (int i = 1; i <= n - 3; i++) {
        int g_cur = S[i+1] - S[i];
        int g_next = S[i+2] - S[i+1];
        if (g_cur > g_prev && g_next < g_cur) m++;
        g_prev = g_cur;
    }
    /* tie stats over Aarr */
    int B = 0, T1 = 0, T0 = 0;
    int i = 0;
    while (i < na) {
        if (Aarr[i] == 0) {
            int j = i; while (j < na && Aarr[j] == 0) j++;
            int r = j - i; B++;
            if (r == 1) T1++; else T0++;
            i = j;
        } else i++;
    }
    int W = 3 - B + 2*T1 + T0;
    out[0] = n; out[1] = m; out[2] = (int)Ssum; out[3] = B; out[4] = T1; out[5] = T0; out[6] = W; out[7] = D;
}

static int cmp_fail(const void *a, const void *b) {
    const Fail *x = (const Fail*)a, *y = (const Fail*)b;
    if (x->N != y->N) return x->N - y->N;
    return x->t - y->t;
}

int main(int argc, char **argv) {
    LIMIT = 10000000;
    if (argc > 1) LIMIT = atoll(argv[1]);
    long long Nstart = (argc > 2) ? atoll(argv[2]) : 32;
    long long Nend   = (argc > 3) ? atoll(argv[3]) : LIMIT;
    build_sieve(LIMIT);

    double ln = log((double)LIMIT);
    /* max |G(N)| occurs at primorial N (mult factor ~4.4x); 20x margin is ample */
    int maxn = (int)(20.0 * LIMIT / (ln * ln)) + 2000;
    int nthreads = omp_get_max_threads();
    fprintf(stderr, "threads=%d LIMIT=%lld np=%lld maxn=%d\n", nthreads, (long long)LIMIT, np, maxn);

    /* ---- self-check: anchor 2^20 and spot checks (only for from-scratch scans) ---- */
    if (Nstart == 32) {
        int *cur = (int*)malloc((size_t)maxn * sizeof(int));
        int *nxt = (int*)malloc((size_t)maxn * sizeof(int));
        if (LIMIT >= (1<<20)) {
            int out[8]; anchor(1<<20, cur, nxt, out);
            printf("ANCHOR 2^20: n=%d m=%d S=%d B=%d T1=%d T0=%d W=%d D=%d\n",
                   out[0], out[1], out[2], out[3], out[4], out[5], out[6], out[7]);
        }
        int spot[] = {5188, 8656, 31624, 31642, 43346, 69970};
        for (int si = 0; si < 6; si++) {
            if (spot[si] <= LIMIT) {
                int chain[16], nc, t = check_N(spot[si], cur, nxt, chain, &nc);
                printf("SPOT N=%d: t=%d chain=[", spot[si], t);
                for (int i = 0; i < nc; i++) printf("%d%s", chain[i], i+1<nc?",":"");
                printf("]\n");
            }
        }
        free(cur); free(nxt);
    }
    fflush(stdout);

    /* ---- census ---- */
    Fail *fails = (Fail*)malloc(sizeof(Fail) * 1000000ULL);
    long long fail_count = 0;

    #pragma omp parallel
    {
        int *cur = (int*)malloc((size_t)maxn * sizeof(int));
        int *nxt = (int*)malloc((size_t)maxn * sizeof(int));
        int chain[16];
        int N;
        #pragma omp for schedule(static)
        for (N = (int)Nstart; N <= (int)Nend; N += 2) {
            int nc, t = check_N(N, cur, nxt, chain, &nc);
            if (t >= 0) {
                long long idx;
                #pragma omp critical
                { idx = fail_count++; }
                if (idx < 1000000) {
                    fails[idx].N = N; fails[idx].t = t; fails[idx].nchain = nc;
                    memcpy(fails[idx].chain, chain, (size_t)nc * sizeof(int));
                }
            }
        }
        free(cur); free(nxt);
    }

    long long total = fail_count;
    if (total > 1000000) total = 1000000;
    qsort(fails, (size_t)total, sizeof(Fail), cmp_fail);

    int per_round_count[16] = {0}, per_round_largest[16] = {0};
    int in_range = 0;
    long long largest_fail = 0;
    for (long long i = 0; i < total; i++) {
        int t = fails[i].t;
        if (t >= 0 && t < 16) {
            per_round_count[t]++;
            if (fails[i].N > per_round_largest[t]) per_round_largest[t] = fails[i].N;
        }
        if (fails[i].N >= 31625 && fails[i].N <= 70000) in_range++;
        if (fails[i].N > largest_fail) largest_fail = fails[i].N;
    }
    printf("CENSUS total failures = %lld\n", total);
    for (int t = 0; t < 16; t++) if (per_round_count[t])
        printf("  round t=%d: count=%d largest=%d\n", t, per_round_count[t], per_round_largest[t]);
    printf("failures in [31625,70000] = %d\n", in_range);
    printf("largest failure N = %lld\n", largest_fail);
    /* first failure after 70000 */
    long long first_after = 0; int first_after_t = -1; int first_after_nc = 0; int first_after_chain[16];
    for (long long i = 0; i < total; i++) {
        if (fails[i].N > 70000) {
            first_after = fails[i].N; first_after_t = fails[i].t; first_after_nc = fails[i].nchain;
            memcpy(first_after_chain, fails[i].chain, sizeof(int)*fails[i].nchain);
            break;
        }
    }
    if (first_after) {
        printf("first failure after 70000: N=%lld t=%d chain=[", first_after, first_after_t);
        for (int i = 0; i < first_after_nc; i++) printf("%d%s", first_after_chain[i], i+1<first_after_nc?",":"");
        printf("]\n");
    } else {
        printf("no failures after 70000\n");
    }

    /* full list to file */
    char fname[256];
    snprintf(fname, sizeof(fname), "F:\\GoldBach\\hpe_work\\census3\\failures_%lld_%lld.txt", Nstart, Nend);
    FILE *fp = fopen(fname, "w");
    if (fp) {
        for (long long i = 0; i < total; i++) {
            fprintf(fp, "%d %d", fails[i].N, fails[i].t);
            for (int j = 0; j < fails[i].nchain; j++) fprintf(fp, " %d", fails[i].chain[j]);
            fprintf(fp, "\n");
        }
        fclose(fp);
    }
    return 0;
}
