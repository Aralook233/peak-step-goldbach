#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify (2,4,2,10,2,10) against the report's EXACT cover-fact functions."""
import sys
sys.path.insert(0, r"F:\GoldBach\hpe_work\automaton")
from final import cover_fact_admissible_len, max_admissible_len_all
from automaton import mean_of_gapword

def show(word):
    from fractions import Fraction
    print(f"word={word}  mean(w)={mean_of_gapword(word)}")
    primes=[3,5,7,11,13]
    for q in primes:
        print(f"   q={q}: admissible_len(60)={cover_fact_admissible_len(word,q,60)}")
    print(f"   ALL(q<=13): max_adm_len = {max_admissible_len_all(word,primes,60)}")

for w in [(2,4,2,10,2,10),(2,4,2,4),(2,4,2,12),(2,4,2,4,2,6,2,4)]:
    show(w)
    print()
