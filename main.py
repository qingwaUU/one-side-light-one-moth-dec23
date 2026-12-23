"""One Side Light, One Moth — a reusable image prompt entry.

The recipe is deliberately small and physical. Keep the subject sharp and
lit from one side only, so form, texture, and shadow do the work that vague
praise usually tries to do. Put it against a worn plain background and show
it mid-use rather than posed, because scuffs, creases, and a moment caught
in progress read as believable instead of staged.

The forced detail is the white moth blurring across one corner, repeated
in the second line so it cannot be dropped as decoration. That small,
specific accident gives every image a shared signature and a sense of a
real instant, while the [subject] slot stays open: the same frame works
for a portrait, a product, an animal, or a street scene without rewriting
the light, background, or mood.

There are no generic quality words here — no stunning, beautiful,
realistic, or 8k — because those tell a model nothing it can draw. Side
light, worn surfaces, mid-use action, and one blurred moth are all things
it can actually render.
"""

import os

ENTRY = (
    "[subject] sharp in one side light, worn plain background, mid-use; "
    "a white moth blurs across one corner.\n"
    "A white moth, wings blurred."
)

assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1..140"
assert ENTRY.count("\n") == 1 and len(ENTRY.splitlines()) == 2, "entry must be exactly two lines"
for word in ("stunning", "beautiful", "realistic", "8k"):
    assert word not in ENTRY.lower(), f"generic quality word in entry: {word}"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(".", "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"total chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
