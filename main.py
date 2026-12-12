"""Entry: the Wi-Fi's excuse for dropping, in its own voice.

Revision: microwave interference plus blinking-lights voice.
"""
import os

TEXT = (
    "Sorry I dropped you: the microwave was screaming in my frequency, 23 devices "
    "were gossiping at once, and I needed a minute to blink alone."
)


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
