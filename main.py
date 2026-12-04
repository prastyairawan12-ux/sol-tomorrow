"""SOL Tomorrow entry generator.

Writes the chosen prediction to /output/entry.txt, verifies it after
writing, and enforces the bounty gate (1-300 chars).
"""

import hashlib
import pathlib
import sys

TEXT = (
    "SOL closes 5 December at $66: the bounce from $62 fades under heavy "
    "supply near $70, and SOL drifts sideways. "
    "Wrong if it reclaims $71 on strong volume."
)

# Expected SHA-256 of TEXT encoded as UTF-8, no trailing newline.
EXPECTED_SHA256 = (
    "8a8101029badd49a8480a8f6e8ae8f3e3828d5ddb950e3d02896f76ad2ae0cdd"
)

OUTPUT = pathlib.Path("/output/entry.txt")


def main() -> int:
    if not 1 <= len(TEXT) <= 300:
        print(f"error: entry length {len(TEXT)} outside 1-300 chars", file=sys.stderr)
        return 1
    if TEXT != TEXT.strip() or "  " in TEXT:
        print("error: entry has leading/trailing whitespace or double spaces",
              file=sys.stderr)
        return 1
    if hashlib.sha256(TEXT.encode("utf-8")).hexdigest() != EXPECTED_SHA256:
        print("error: in-memory entry text does not match EXPECTED_SHA256",
              file=sys.stderr)
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(TEXT.encode("utf-8"))
    raw = OUTPUT.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if raw != TEXT.encode("utf-8") or digest != EXPECTED_SHA256:
        print(f"error: verify-after-write failed (sha256 {digest})",
              file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({len(TEXT)} chars)")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
