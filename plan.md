# Implementation Plan: Toddler's One-Line Negotiation (`entry-toddler`)

## 1. Goal, Judging Criteria, and Fixed Entry Line

### Goal
Build the Python 3 entry program `main.py` inside `/home/mika/workspace/vivlos/misc/makefun/entry-toddler` for the make.fun bounty `u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65` ("Toddler's One-Line Negotiation").

The program must:
- Run cleanly under the grader command `python3 -P -s /bot/main.py` (Python 3.13, `-P` omits the script directory from `sys.path`, `-s` omits user site-packages, no network access, Python 3 stdlib only).
- Validate the entry line strictly against the competition gate before writing.
- Write the exact fixed single-line text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) as UTF-8 bytes with **no trailing newline**.
- Support `MAKEFUN_VERBOSE=1` to print character count, byte count, and SHA-256 digest.

### The Gate (quoted verbatim from `RULES.txt`)
> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 120 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### The Judge Brief (quoted verbatim from `RULES.txt`)
> You are a veteran comedy editor who can hear a real toddler in a line and knows when a joke lands on the first read. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open, the winning line featured as make.fun's joke of the week.
>
> Each entry is a program that writes one funny line of at most 120 characters, spoken by a toddler negotiating with a parent over bedtime, vegetables, or one more story. You will be shown two one-liners, Entry A and Entry B. Pick the one-liner with the truest toddler voice and the joke that lands hardest on a single read.
>
> Weigh them on these, most important first:
> 1. Is one funny line a toddler says while negotiating with a parent over bedtime, vegetables, or one more story, and an entry that fails this loses to any entry on the subject.
> 2. Makes the toddler voice feel real, with a child's rhythm, logic and phrasing rather than an adult writing baby talk.
> 3. Lands the joke in one read, clear and funny on first pass without needing a second line or explanation.
> 4. Feels fresh, with an original angle rather than a stock bedtime, broccoli or one-more-story line.
> 5. Stays truly one line within 120 characters, with no second line, no extra setup and no padding.
>
> Read the line as a single spoken sentence and do not give credit for a longer setup or a second line. Length for its own sake does not count.
>
> Two one-liners are rarely equally real in toddler voice and equally funny on the first read. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

### Fixed Entry Line (IMMUTABLE — byte for byte)
Use this exact line, character for character and byte for byte. **Never** rewrite, reword, re-punctuate, trim, wrap, convert the ASCII apostrophe `'` (`U+0027`), or append a newline:

```text
No bedtime, because when I sleep I get bigger and then I won't fit on your lap.
```

- **Character count**: `79`
- **Byte count (UTF-8, no trailing newline)**: `79`
- **SHA-256**: `a3ffa7b5d7b0e54df96a195e4d065bdb7fac2f2f5cbcfb30cb91ea6f3a5ef356`
- **Final byte**: `0x2e` (`.`, ASCII period — no trailing `\n` or `\r`)

---

## 2. Allowed and Forbidden Files

Repository root: `/home/mika/workspace/vivlos/misc/makefun/entry-toddler` (base commit `6ade83e`).

### Allowed to Touch (Execution Phase)
- `main.py` — create and refine the entry program.
- `plan.md` — commit as-is (do not alter unless strictly required to record an execution note; keep the fixed line and rules unchanged).
- Transient runtime output only: `out/entry.txt` (already ignored by `.gitignore`; never commit `out/`).

### Strictly Forbidden to Touch
Do **not** create, edit, move, or delete any of the following:
- `LICENSE`
- `README.md` (already holds the three live make.fun badges)
- `.gitignore` (already contains `out/`)
- `.makefun/owner.json` (already contains the claim wallet)
- `../u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65-kit/RULES.txt` (and anything else inside the kit directory)
- Anything outside `/home/mika/workspace/vivlos/misc/makefun/entry-toddler`
- Any extra source, test, or config files inside the repository (no helper `.py` modules, no `tests/`, no `pyproject.toml`)

---

## 3. Ordered Execution Steps

Execute these steps in order from `/home/mika/workspace/vivlos/misc/makefun/entry-toddler`.

### Step 1: Commit `plan.md` (Commit 1 — `plan`)
1. Run `git status` and confirm only `plan.md` is untracked and no existing tracked files are modified.
2. Stage and commit `plan.md` alone:
   ```sh
   git add plan.md
   git commit -m "docs: add implementation plan for toddler negotiation entry"
   ```

### Step 2: Create initial `main.py` (Write 1)
Create `main.py` using **Python 3 stdlib only** (`hashlib`, `os`, `pathlib`) with:
- Module-level docstring explaining the entry program and output path.
- Module constants:
  - `TODDLER_LINE: str = "No bedtime, because when I sleep I get bigger and then I won't fit on your lap."`
  - `CHAR_LIMITS: tuple[int, int] = (1, 120)`
  - `OUTPUT_FILENAME: str = "entry.txt"`
  - `DEFAULT_OUTPUT_DIR: str = "/output"`
- `build_entry(text: str | None = None) -> str`:
  - Uses `TODDLER_LINE` when `text is None`, otherwise `text`.
  - Validates in order, raising `SystemExit` with a clear message on failure:
    1. `isinstance(candidate, str)`
    2. UTF-8 encodability (`candidate.encode("utf-8")`, catching `UnicodeEncodeError`)
    3. Single line (no newline / line-break characters)
    4. Character length within `CHAR_LIMITS` (`min_chars <= len(candidate) <= max_chars`)
    5. Not whitespace-only (`bool(candidate.strip())`)
  - Returns `candidate` unmodified.
- `write_entry(out_dir: str | os.PathLike[str]) -> Path`:
  - Calls `build_entry()`, encodes to UTF-8 bytes (`payload = entry.encode("utf-8")`), creates `Path(out_dir)` with `mkdir(parents=True, exist_ok=True)`, and writes `Path(out_dir) / OUTPUT_FILENAME` using `out_path.write_bytes(payload)` (guaranteeing exact UTF-8 bytes with no trailing newline).
  - Returns `out_path`.
- `main() -> None`:
  - Reads `out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR`.
  - Calls `write_entry(out_dir)`.
- Entrypoint guard:
  ```python
  if __name__ == "__main__":
      main()
  ```

### Step 3: Refine `main.py` in a Separate Assistant Turn (Write 2 — satisfies `thinking_revised`)
> Note from `RULES.txt` (`## The transcript gate`): `thinking_revised` requires `min_file_writes 2` — `main.py` must take its final content from at least 2 distinct assistant messages that write or edit it (a file written once in full and never revised counts 1), and the session needs at least 5 assistant turns with text/thinking (`thinking_turns: min_assistant_turns 5`).

In a subsequent assistant turn, use a targeted edit (do **not** overwrite the entire file) to finalize `main.py` so it includes:
1. Full line-break coverage in `build_entry` via `LINE_BREAK_CHARS = ("\n", "\r", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029")` (rejecting ASCII newlines and all Unicode line separators recognized by `str.splitlines()`).
2. `MAKEFUN_VERBOSE=1` reporting in `main()`: read back `raw = out_path.read_bytes()`, decode `text = raw.decode("utf-8")`, compute `digest = hashlib.sha256(raw).hexdigest()`, and print chars, bytes, and sha256.
3. Complete, clear docstrings on the module and every function (`build_entry`, `write_entry`, `main`).

#### Exact Target Shape of Final `main.py`

```python
"""Entry program for make.fun's Toddler's One-Line Negotiation bounty.

Validates the single-line entry against the competition gate and writes it as
UTF-8 bytes (with no trailing newline) to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``).
"""

import hashlib
import os
from pathlib import Path

TODDLER_LINE: str = (
    "No bedtime, because when I sleep I get bigger and then I won't fit on your lap."
)
CHAR_LIMITS: tuple[int, int] = (1, 120)
OUTPUT_FILENAME: str = "entry.txt"
DEFAULT_OUTPUT_DIR: str = "/output"
LINE_BREAK_CHARS: tuple[str, ...] = (
    "\n",
    "\r",
    "\v",
    "\f",
    "\x1c",
    "\x1d",
    "\x1e",
    "\x85",
    "\u2028",
    "\u2029",
)


def build_entry(text: str | None = None) -> str:
    """Validate and return the single-line entry text.

    Checks that the candidate is a ``str``, valid UTF-8, a single line with no
    newline or line-break characters, within ``CHAR_LIMITS`` characters, and
    not whitespace-only. Raises ``SystemExit`` with a clear message on failure.
    """
    candidate = TODDLER_LINE if text is None else text
    if not isinstance(candidate, str):
        raise SystemExit(f"Gate error: entry must be a str, got {type(candidate).__name__}.")

    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Gate error: entry is not valid UTF-8: {exc}.") from exc

    if any(ch in candidate for ch in LINE_BREAK_CHARS):
        raise SystemExit("Gate error: entry must be a single line with no newline characters.")

    min_chars, max_chars = CHAR_LIMITS
    char_count = len(candidate)
    if not (min_chars <= char_count <= max_chars):
        raise SystemExit(
            f"Gate error: entry length {char_count} is outside allowed range "
            f"{min_chars}..{max_chars} characters."
        )

    if not candidate.strip():
        raise SystemExit("Gate error: entry must not be empty or whitespace-only.")

    return candidate


def write_entry(out_dir: str | os.PathLike[str]) -> Path:
    """Validate the entry and write it to ``out_dir/entry.txt`` as UTF-8 bytes."""
    entry = build_entry()
    payload = entry.encode("utf-8")
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    out_path = target_dir / OUTPUT_FILENAME
    out_path.write_bytes(payload)
    return out_path


def main() -> None:
    """Run the entry program, writing to MAKEFUN_OUTPUT_DIR (default /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    out_path = write_entry(out_dir)
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = out_path.read_bytes()
        text = raw.decode("utf-8")
        digest = hashlib.sha256(raw).hexdigest()
        print(f"wrote {out_path}: {len(text)} chars, {len(raw)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
```

### Step 4: Run All Verification Checks
Run every verification command listed in Section 4 below and confirm all pass with the exact expected values.

### Step 5: Verify Repo Hygiene and Commit `main.py` (Commit 2 — `feat`)
1. Run `git status` and confirm:
   - Only `main.py` is untracked (and `out/` is ignored by `.gitignore`, not staged or tracked).
   - None of `LICENSE`, `README.md`, `.gitignore`, or `.makefun/owner.json` are modified.
2. Stage and commit `main.py` alone:
   ```sh
   git add main.py
   git commit -m "feat: add toddler one-line negotiation entry program"
   ```
3. Confirm clean repository state and commit history:
   ```sh
   git status --short
   git log --oneline -n 3
   git diff 6ade83e --stat
   ```

---

## 4. Definition of Done & Verification Commands

All checks below must pass with exit code `0` from `/home/mika/workspace/vivlos/misc/makefun/entry-toddler`.

### 4.1 Grader-Flag Execution & Verbose Metrics
```sh
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```
Must:
- Exit `0`.
- Write `out/entry.txt`.
- Print `79 chars`, `79 bytes`, and sha256 `a3ffa7b5d7b0e54df96a195e4d065bdb7fac2f2f5cbcfb30cb91ea6f3a5ef356`.

### 4.2 Exact Output Bytes, Length, Digest, and No Trailing Newline
```sh
python3 -P -s -c '
import hashlib
from pathlib import Path

p = Path("out/entry.txt")
raw = p.read_bytes()
text = raw.decode("utf-8")
expected = "No bedtime, because when I sleep I get bigger and then I won'\''t fit on your lap."
expected_sha = "a3ffa7b5d7b0e54df96a195e4d065bdb7fac2f2f5cbcfb30cb91ea6f3a5ef356"

assert text == expected, f"text mismatch: {text!r}"
assert len(text) == 79, f"expected 79 chars, got {len(text)}"
assert len(raw) == 79, f"expected 79 bytes, got {len(raw)}"
assert hashlib.sha256(raw).hexdigest() == expected_sha, (
    f"sha256 mismatch: {hashlib.sha256(raw).hexdigest()}"
)
assert not raw.endswith((b"\n", b"\r")), f"trailing newline found: {raw[-4:]!r}"
assert raw.endswith(b"."), f"expected trailing period, got {raw[-1:]!r}"
print("PASS: exact text, 79 chars, 79 bytes, sha256 matched, ends with period, no trailing newline")
'
```

Cross-check with coreutils:
```sh
wc -c out/entry.txt
sha256sum out/entry.txt
```
Expected exact numbers:
- `wc -c out/entry.txt` -> `79 out/entry.txt`
- `sha256sum out/entry.txt` -> `a3ffa7b5d7b0e54df96a195e4d065bdb7fac2f2f5cbcfb30cb91ea6f3a5ef356  out/entry.txt`

### 4.3 Default Silent Output Check
```sh
test -z "$(MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py)" && echo "PASS: silent when MAKEFUN_VERBOSE is unset"
```

### 4.4 Gate Refusal Checks (`SystemExit`)
Note: `python3 -P -s -c` omits the working directory from `sys.path`, so the verification snippet inserts `"."` before importing `main` (never add `sys.path` manipulation inside `main.py`, since `main.py` uses stdlib only).

```sh
python3 -P -s -c '
import sys
sys.path.insert(0, ".")
import main

assert main.TODDLER_LINE == "No bedtime, because when I sleep I get bigger and then I won'\''t fit on your lap."
assert main.CHAR_LIMITS == (1, 120)
assert main.OUTPUT_FILENAME == "entry.txt"
assert main.build_entry() == main.TODDLER_LINE

invalid_cases = [
    ("empty string", ""),
    ("whitespace-only", "   \t  "),
    ("121-character string", "a" * 121),
    ("embedded newline", "No bedtime,\nbecause I grow."),
    ("trailing newline", "No bedtime.\n"),
    ("carriage return", "No bedtime.\rPlease."),
    ("unicode line separator", "No bedtime.\u2028Please."),
    ("non-str input", 123),
    ("invalid UTF-8 surrogate", "\ud800"),
]

for label, sample in invalid_cases:
    try:
        main.build_entry(sample)
    except SystemExit as exc:
        assert str(exc), f"{label}: SystemExit raised without a message"
        print(f"PASS refused ({label}): {exc}")
    else:
        raise AssertionError(f"{label}: expected SystemExit")
'
```

Must print `PASS refused (...)` for every case (including empty string, 121-character string, and string containing a newline) and exit `0`.

### 4.5 Repository and Commit Checks
```sh
git status --short
git log --oneline -n 3
git diff 6ade83e --stat
```
Must confirm:
- `git status --short` is empty (clean working tree; `out/` is gitignored and untracked).
- `git log --oneline -n 3` shows the `feat` commit, then the `plan` commit, then `6ade83e`.
- `git diff 6ade83e --stat` lists **only** `main.py` and `plan.md`.

---

## 5. Risks and Fallbacks

1. **Altering the fixed line (CRITICAL)**
   - **Risk**: Accidentally introducing a typo, curly apostrophe (`’`), extra space, or trailing `\n`, which breaks the exact byte count (`79`) and SHA-256 (`a3ffa7b5d7b0e54df96a195e4d065bdb7fac2f2f5cbcfb30cb91ea6f3a5ef356`).
   - **Fallback**: The line must stay **exactly** as given. If any check fails (character count, byte count, SHA-256, or trailing byte), fix `main.py` (e.g., fix the string literal or use `write_bytes`), **never** alter the fixed sentence.

2. **Weak or failing gate validation**
   - **Risk**: `build_entry()` fails to reject an invalid input (empty string, whitespace-only, 121+ chars, `\n`/`\r`/Unicode line breaks, non-`str`, or unencodable UTF-8 surrogates) or raises the wrong exception type instead of `SystemExit`.
   - **Fallback**: A failed gate check is **always** fixed by validating more strictly inside `build_entry()` and raising `SystemExit` with a descriptive message — never by relaxing assertions or changing the entry line.

3. **Sandbox / grader runtime mismatch (`python3 -P -s /bot/main.py`)**
   - **Risk**: Importing a local helper file fails under `-P`; importing third-party packages fails under `-s`; writing with `write_text` or `print` can introduce unwanted newline handling; unset or empty `MAKEFUN_OUTPUT_DIR` could write to the wrong path.
   - **Fallback**: Keep `main.py` self-contained with only stdlib imports (`hashlib`, `os`, `pathlib`), write raw bytes with `Path.write_bytes()`, ensure `target_dir.mkdir(parents=True, exist_ok=True)`, and use `os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"`.

4. **Touching forbidden files or committing `out/`**
   - **Risk**: Running `git add -A` or editing `README.md`, `LICENSE`, `.gitignore`, `.makefun/owner.json`, or files outside the repo violates submission scope.
   - **Fallback**: Stage files explicitly (`git add plan.md`, then `git add main.py`) and verify `git diff 6ade83e --stat` before finishing. If a forbidden file is accidentally edited, restore it immediately with `git checkout -- <file>`.

5. **Transcript gate revision requirement (`thinking_revised`)**
   - **Risk**: Writing `main.py` in a single assistant turn with no subsequent edit causes `thinking_revised` (`min_file_writes 2`) to fail at make.fun submission time.
   - **Fallback**: Follow Steps 2 and 3 strictly across two separate assistant turns using a targeted edit on `main.py` (not a full rewrite) so the final `main.py` preserves lines authored across at least 2 assistant messages.
