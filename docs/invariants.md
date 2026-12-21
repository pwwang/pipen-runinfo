# Implicit invariants — `pipen-runinfo`

Scope: `pipen-runinfo` script injection of session-info blocks for python/R/bash. Python future-import placement is the subtle part.

Status legend: **proven** = step-by-step argument from cited lines (plus tests where noted); **argued-only** = argued from cited lines and/or a bounded hypothesis search, not a proof; **counterexample found** = minimized failing case saved as an `xfail` test in `tests/test_invariants.py`; **unverified** = not established.

| ID | Invariant | Location | Status | Opt-relevant | Evidence |
|----|-----------|----------|--------|--------------|----------|
| INV-1 | `_leading_is_inert(chunk)` is True exactly for empty text, comments/whitespace, or a single module docstring | `pipen_runinfo/session_info.py:89-124` | proven | No | Argument: empty/whitespace -> True (104-105); parses chunk with `ast.parse`, SyntaxError -> False (107-111); no body -> True (113-114); more than one statement -> False (116-117); only an `ast.Expr` string constant -> True (119-124). Deterministic tests `test_leading_is_inert_examples` cover all branches. |
| INV-2 | `inject_session_code_python` never creates a SyntaxError by placing injected code before a real `from __future__ import annotations` | `pipen_runinfo/session_info.py:127-162` | proven | YES — injected script becomes `job.script`; its content participates in job cache mtime/content stability | Argument: if there is no future import, code is prepended (149-150). With a match, if the prefix is inert the order is `prefix, future import, code, rest` (157-159) — future import stays before all non-docstring statements; otherwise the match is treated as being inside a string and code is prepended (161-162), keeping the original script syntactically intact. Deterministic ordering tests `test_inject_python_ordering`. |
| INV-3 | `inject_session_code_python` output still contains exactly one `from __future__ import annotations` line when the input had one | `pipen_runinfo/session_info.py:148-159` | proven | No | Argument: split with maxsplit=1 removes the first match from the remainder; the inert branch re-emits it once (159); the non-inert branch falls through to prepend without adding another (162). Note: a second future-import string later in the script that is a real statement is illegal Python input already; a match inside a string is left alone. Deterministic test `test_inject_python_future_once`. |
| INV-4 | Session-info injection is skipped when the script has no future import and a shebang; `ignore_firstline_dedent` is applied first | `pipen_runinfo/session_info.py:142-150; pipen/utils.py:382-400` | argued-only | No | Argument: line 147 dedents ignoring leading blank lines; the injected python block is prepended before the script (150). For bash/R the injected code is wrapped differently (`inject_session_code_r` 227-243, bash template after 246) and was not exhaustively checked. Argued-only. |
| INV-5 | The injected session-info hook must not mask the original job failure | `pipen_runinfo/session_info.py:18-74, 167-223` | argued-only | No | Argument: python writes in an atexit handler (72-74); R wraps `.Last` in `tryCatch` and prints a warning on error (191-200); bash uses a function. Argued from code; shell behavior under `set -e` not proven. |

## Details
### INV-1
- Invariant: `_leading_is_inert(chunk)` is True exactly for empty text, comments/whitespace, or a single module docstring
- Location: `pipen_runinfo/session_info.py:89-124`
- Status: **proven**
- Optimization relevance: No
- Evidence: Argument: empty/whitespace -> True (104-105); parses chunk with `ast.parse`, SyntaxError -> False (107-111); no body -> True (113-114); more than one statement -> False (116-117); only an `ast.Expr` string constant -> True (119-124). Deterministic tests `test_leading_is_inert_examples` cover all branches.

### INV-2
- Invariant: `inject_session_code_python` never creates a SyntaxError by placing injected code before a real `from __future__ import annotations`
- Location: `pipen_runinfo/session_info.py:127-162`
- Status: **proven**
- Optimization relevance: YES — injected script becomes `job.script`; its content participates in job cache mtime/content stability
- Evidence: Argument: if there is no future import, code is prepended (149-150). With a match, if the prefix is inert the order is `prefix, future import, code, rest` (157-159) — future import stays before all non-docstring statements; otherwise the match is treated as being inside a string and code is prepended (161-162), keeping the original script syntactically intact. Deterministic ordering tests `test_inject_python_ordering`.

### INV-3
- Invariant: `inject_session_code_python` output still contains exactly one `from __future__ import annotations` line when the input had one
- Location: `pipen_runinfo/session_info.py:148-159`
- Status: **proven**
- Optimization relevance: No
- Evidence: Argument: split with maxsplit=1 removes the first match from the remainder; the inert branch re-emits it once (159); the non-inert branch falls through to prepend without adding another (162). Note: a second future-import string later in the script that is a real statement is illegal Python input already; a match inside a string is left alone. Deterministic test `test_inject_python_future_once`.

### INV-4
- Invariant: Session-info injection is skipped when the script has no future import and a shebang; `ignore_firstline_dedent` is applied first
- Location: `pipen_runinfo/session_info.py:142-150; pipen/utils.py:382-400`
- Status: **argued-only**
- Optimization relevance: No
- Evidence: Argument: line 147 dedents ignoring leading blank lines; the injected python block is prepended before the script (150). For bash/R the injected code is wrapped differently (`inject_session_code_r` 227-243, bash template after 246) and was not exhaustively checked. Argued-only.

### INV-5
- Invariant: The injected session-info hook must not mask the original job failure
- Location: `pipen_runinfo/session_info.py:18-74, 167-223`
- Status: **argued-only**
- Optimization relevance: No
- Evidence: Argument: python writes in an atexit handler (72-74); R wraps `.Last` in `tryCatch` and prints a warning on error (191-200); bash uses a function. Argued from code; shell behavior under `set -e` not proven.
