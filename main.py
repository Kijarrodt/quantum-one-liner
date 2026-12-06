"""Quantum One-Liner Sprint.

Writes one funny line about quantum physics to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, single line, no trailing newline.
"""
import os

LINE = (
    "Schrödinger's cat applied for the job: simultaneously the perfect hire "
    "and dead on arrival, so HR still hasn't opened the box."
)

MAX_LEN = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_LEN, f"LINE length {len(LINE)} outside 1-{MAX_LEN}"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert "  " not in LINE, "LINE must not contain double spaces"
    assert "Schrödinger" in LINE, "LINE must name the quantum subject"
    assert LINE.strip() == LINE, "LINE must not have leading/trailing whitespace"
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(out, 0o644)
    # Round-trip check: read back exactly what was written.
    with open(out, "rb") as f:
        raw = f.read()
    assert raw == LINE.encode("utf-8"), "round-trip mismatch"
    assert not raw.endswith(b"\n"), "entry must not end with a trailing newline"


if __name__ == "__main__":
    main()
