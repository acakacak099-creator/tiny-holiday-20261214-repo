"""Write the Tiny Holiday entry to entry.txt."""

import os

ENTRY = (
    "Second-Sock Day: wear the odd sock you always skip, "
    "and let it pick one tiny detour on your way home."
)


def main():
    # Grader mounts /output; MAKEFUN_OUTPUT_DIR lets us test elsewhere.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
