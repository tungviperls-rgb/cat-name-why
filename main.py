"""Your Cat's Name and Why It's Called That — make.fun entry.

Writes one line — a cat's name and the real reason behind it — to
$MAKEFUN_OUTPUT_DIR/entry.txt (and prints it).

Stdlib only. No network. No PIL.
"""

import os

LINE = "Taxman, because he takes a third of my chair, my dinner, and my sleep, and gives nothing back."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader mounts /output writable but reads the file back as another
    # user, so make the deliverable world-readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
