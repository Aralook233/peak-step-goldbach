# -*- coding: utf-8 -*-
"""Generate the concrete dangerous-template list (fixed gaps, no brute-force search).
Writes templates.txt (one template per line: "name gap0 gap1 ... gap_{L-1}")."""
import json

def alt(k, a, b):
    return [a if i % 2 == 0 else b for i in range(2*k+1)]

templates = []
def add(name, gaps):
    templates.append((name, list(gaps)))

# Upper wall (round-0): 5m > 2n
add("minimal_violator_n12_span56", [2,10,2,10,2,4,2,10,2,10,2])
add("alternation_k5_n12", alt(5, 14, 16))
add("alternation_k6_n14", alt(6, 2, 208))
add("alternation_k7_n16", alt(7, 2, 208))
add("alternation_k8_n18", alt(8, 22, 188))
add("alternation_k9_n20", alt(9, 22, 188))
# big-span palindromes (u24 g9/g10)
g9  = [30,2280]*10 + [2286,2478,6,2478,2286] + list(reversed([30,2280]*10))
g10 = [880,1430]*11 + [1474,1680,6,1680,1474] + list(reversed([880,1430]*11))
add("bigspan_k9_n46", g9)
add("bigspan_k10_n50", g10)

# Lower wall round-0 (5m < n, flat m=0)
for h in (6, 30, 210, 2310):
    add(f"flat_h{h}_n9", [h]*8)

# Round-1 lower
for k in (3, 10, 26):
    add(f"two42_{k}", [2,4,2]*k)
for h in (6, 12, 30, 210, 2310):
    add(f"F4_h{h}", [h+2, h, h-2, h])

with open("templates.txt", "w") as f:
    for name, gaps in templates:
        f.write(name + " " + " ".join(str(x) for x in gaps) + "\n")

print(f"wrote templates.txt: {len(templates)} templates")
for name, gaps in templates:
    n = len(gaps)+1
    # peak count
    m = sum(1 for i in range(1, len(gaps)-1) if gaps[i-1] < gaps[i] and gaps[i+1] < gaps[i])
    print(f"  {name:28s} n={n:3d} m={m:3d} span={sum(gaps):7d} 5m-2n={5*m-2*n:4d} 5m-n={5*m-n:4d}")
