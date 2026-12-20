"""Entry program for make.fun's Toddler's One-Line Negotiation bounty.

Validates the single-line entry against the competition gate and writes it as
UTF-8 bytes (with no trailing newline) to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``). When ``MAKEFUN_VERIFY=1``, it re-reads the
written file and checks its sha256 against ``EXPECTED_SHA256``.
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
EXPECTED_SHA256: str = "a3ffa7b5d7b0e54df96a195e4d065bdb7fac2f2f5cbcfb30cb91ea6f3a5ef356"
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
    if os.environ.get("MAKEFUN_VERIFY") == "1":
        raw = out_path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest != EXPECTED_SHA256:
            raise SystemExit(
                f"Verification error: sha256 {digest} does not match expected {EXPECTED_SHA256}."
            )
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = out_path.read_bytes()
        text = raw.decode("utf-8")
        digest = hashlib.sha256(raw).hexdigest()
        print(f"wrote {out_path}: {len(text)} chars, {len(raw)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
