"""Santa's Late Delivery Excuse: print one line to /output/entry.txt.

The joke: Santa, of all people, stopped by a polite little sign on a chimney.
He is warm, frazzled and far too respectful, which is exactly why he is late.
Deterministic: the same line every run, no randomness, no clock, no input.
"""

import os

LINE = (
    "Sorry I'm late \u2014 your chimney said 'No Soliciting', "
    "so I stood there respecting it for three hours."
)


def output_path():
    """The grader mounts /output; locally, fall back to ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
