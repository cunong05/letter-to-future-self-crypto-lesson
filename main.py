"""Letter to Your Future Self: One Crypto Lesson (make.fun entry).

Writes the letter to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, standard library only.
"""

import os

LETTER = """Dear future me,

Remember the night you sold at the bottom because the chart scared you, then watched it climb all week? The lesson was not "be braver" — it was "decide before the fear arrives." Now you write the plan down, set the exit in advance, and let the plan do the panicking for you. If you are reading this after another red day, trust the plan, not the feeling. You already paid for this lesson once. Do not buy it again.

— Past you"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"Wrote {path} ({len(LETTER)} chars)")


if __name__ == "__main__":
    main()
