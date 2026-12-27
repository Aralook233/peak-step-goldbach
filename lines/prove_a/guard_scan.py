#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Guardrail scan for PeakReduce.lean.

Replicates the forbidden-token rules of goldbach_cli/lean_guard.py
(DEFAULT_FORBIDDEN regex, verbatim) plus explicit checks requested by
the lead: sorry/admit/axiom/opaque/unsafe/partial/native_decide/bv_decide,
double quotes, guillemets, a%b without spaces, interval_cases/fin_cases
combined with try decide, and non-@[simp] attributes.
"""

import re
import sys

_GUARD_BOUND_L = r"(?<![A-Za-z0-9_])"
_GUARD_BOUND_R = r"(?![A-Za-z0-9_])"

FORBIDDEN_DECIDE_RE = re.compile(r"\b(?:native_decide|native|bv_decide)\b")

DEFAULT_FORBIDDEN = re.compile("".join([
    r'"|[«»]|simproc|builtin_|ofReduce|reduceNat|reduceBool|', FORBIDDEN_DECIDE_RE.pattern,
    r"|" + _GUARD_BOUND_L + r"(?:Lean|System|IO|Elab|Meta|Lake|FS|Process|EIO)" + _GUARD_BOUND_R,
    r"|_root_" + _GUARD_BOUND_R + r"|RealWorld|BaseIO|include_str|notation|polyrith|initialize|run_cmd|run_tac|run_elab|run_meta|by_elab",
    r"|" + _GUARD_BOUND_L + r"elab|" + _GUARD_BOUND_L + r"macro|" + _GUARD_BOUND_L + r"syntax" + _GUARD_BOUND_R + r"|" + _GUARD_BOUND_L + r"attribute" + _GUARD_BOUND_R,
    r"|" + _GUARD_BOUND_L + r"axiom" + _GUARD_BOUND_R + r"|" + _GUARD_BOUND_R[:0] + _GUARD_BOUND_L + r"opaque" + _GUARD_BOUND_R + r"|unsafe|" + _GUARD_BOUND_L + r"partial" + _GUARD_BOUND_R + r"|sorry|" + _GUARD_BOUND_L + r"admit" + _GUARD_BOUND_R,
    r"|#[a-z_][a-z_]{2,}|implemented_by|extern",
    r"|`\([a-z]+\||\$\(|%\[|@\[|register_|declare_|lcProof|lcUnreachable|" + _GUARD_BOUND_L + r"infix|" + _GUARD_BOUND_L + r"prefix" + _GUARD_BOUND_R + r"|" + _GUARD_BOUND_L + r"postfix" + _GUARD_BOUND_R,
    r"|set_option|binder_predicate|unif_hint|^\s*add_\w+|unseal|compile_inductive|irreducible_def",
]), re.MULTILINE)

_MISSING_MODULO_SPACE = re.compile(r"(?<=[A-Za-z0-9_])(?=%)|(?<=%)(?=[A-Za-z0-9_])")

_GUARD_SIMP_ATTR = re.compile(r"@\[(?:local )?simp\]")
_GUARD_LIMIT_OPTION = re.compile(
    r"set_option (maxRecDepth|maxHeartbeats|synthInstance\.maxSize|synthInstance\.maxHeartbeats) ([0-9]+) in(?![A-Za-z0-9_])"
)

EXPLICIT_WORDS = [
    "sorry", "admit", "axiom", "opaque", "unsafe", "partial",
    "native_decide", "bv_decide", "native", "set_option",
]

ATTRIBUTE_RE = re.compile(r"@\[\s*(.*?)\s*\]", re.DOTALL)
ALLOWED_ATTRS = {"simp", "local simp"}

TACTIC_BOMB_RE = re.compile(
    r"\b(?:interval_cases|fin_cases)\b[^\n;]*(?:\n[^\n;]*){0,3}?<;>\s*try\s*\(?\s*decide(?!\s*\+\s*kernel)\b"
)


def strip_lean_comments(text: str) -> str:
    if "--" not in text and "/-" not in text:
        return text
    out = []
    pos = 0
    depth = 0
    n = len(text)
    while pos < n:
        if depth == 0:
            m = re.search(r"--|/-", text[pos:])
            if not m:
                out.append(text[pos:])
                break
            mstart = pos + m.start()
            out.append(text[pos:mstart])
            if m.group(0) == "--":
                nl = text.find("\n", mstart + 2)
                if nl == -1:
                    break
                pos = nl
            else:
                depth = 1
                pos = mstart + 2
        else:
            m = re.search(r"/-|-/", text[pos:])
            if not m:
                out.append("\n" * text[pos:].count("\n"))
                break
            mstart = pos + m.start()
            out.append("\n" * text[pos:mstart].count("\n"))
            if m.group(0) == "/-":
                depth += 1
            else:
                depth -= 1
                if depth == 0:
                    out.append(" ")
            pos = mstart + 2
    return "".join(out)


def main(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    errors = []
    lines = text.split("\n")

    if "\0" in text:
        errors.append("NUL byte present")
    if "\r" in text:
        errors.append("CR present: file must use LF line endings")
    if re.search(r"[\x00-\x08\x0b-\x1f\x7f]", text.replace("\n", "")):
        errors.append("control characters present")
    if re.search(r"[\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff]", text):
        errors.append("invisible or direction-changing characters present")

    for no, ln in enumerate(lines, 1):
        cleaned = _GUARD_SIMP_ATTR.sub("", _GUARD_LIMIT_OPTION.sub("", ln))
        bad = DEFAULT_FORBIDDEN.search(cleaned)
        if bad:
            errors.append(f"line {no}: forbidden token {bad.group(0)!r}")
        if "%" in ln and _MISSING_MODULO_SPACE.search(ln):
            errors.append(f"line {no}: operator % must be surrounded by spaces")

    for w in EXPLICIT_WORDS:
        if re.search(r"(?<![A-Za-z0-9_])" + re.escape(w) + r"(?![A-Za-z0-9_])", text):
            errors.append(f"explicit word present: {w}")

    for m in ATTRIBUTE_RE.finditer(text):
        body = m.group(1).strip()
        if body not in ALLOWED_ATTRS:
            errors.append(f"attribute @[{body}] not allowed (only @[simp] / @[local simp])")

    stripped = strip_lean_comments(text)
    if TACTIC_BOMB_RE.search(stripped):
        errors.append("proof-bomb pattern interval_cases/fin_cases <;> try decide present")
    if "interval_cases" in stripped or "fin_cases" in stripped:
        errors.append("interval_cases/fin_cases present (flagged for review)")
    if re.search(r"\bdecide\b", stripped) and not re.search(r"decide\s*\+\s*kernel", stripped):
        errors.append("bare decide present (allowed but flagged for review)")

    imports = []
    for ln in lines:
        s = ln.strip()
        if s.startswith("import "):
            imports.append(s[len("import "):].strip())
    for mod in imports:
        if mod != "Mathlib" and not mod.startswith("Mathlib."):
            errors.append(f"import {mod} not in allowed set")

    print(f"file: {path}")
    print(f"lines: {len(lines)}")
    if errors:
        print("GUARD ISSUES:")
        for e in errors:
            print("  -", e)
        print(f"total issues: {len(errors)}")
    else:
        print("GUARD CLEAN")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else r"F:\GoldBach\hpe_work\prove_a\PeakReduce.lean")
