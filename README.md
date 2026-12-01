# Tiny Robot Coffee Buddy

A tiny orange robot with big eyes, holding a cup of coffee with both hands,
on a warm cream background. Cozy warm palette, clean silhouette, ready to be
a little game icon.

## Run

```sh
python3 main.py
```

## Output

- `/output/entry.png` — PNG, 1024x1024, ≤ 1 MiB, byte-identical to `robot.png`.

The program validates the artwork (PNG magic bytes, IHDR dimensions
1024x1024, size ≤ 1,048,576 bytes) before writing it, then re-reads the
output and verifies it byte-for-byte. Standard library only.
