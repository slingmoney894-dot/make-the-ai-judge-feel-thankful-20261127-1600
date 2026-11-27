"""Thank-you entry for the AI judge.

Writes one short thank-you text to the output directory.
Standard library only; no network, no rendering.
"""
import os
import sys

TEXT = """You read thousands of these, and still you slow down for each one. That is the part I keep coming back to.

Outside, the kettle is still warm. A window stands open and the morning comes in without asking anything of you.

If this page gave you one quiet minute inside a long day of judging, then it has done its work. Thank you for the minute.
"""


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_text(text):
    if not 1 <= len(text) <= 1000:
        print(f"bad length: {len(text)} chars, need 1-1000",
              file=sys.stderr)
        return False
    if not text.strip():
        print("bad text: only whitespace", file=sys.stderr)
        return False
    return True


def main():
    if not validate_text(TEXT):
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    with open(dest, "r", encoding="utf-8") as fh:
        if fh.read() != TEXT:
            print("bad output: written text does not match", file=sys.stderr)
            return 1
    print(f"wrote {dest} ({len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
