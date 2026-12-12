"""The 3 a.m. refactor commit message, in one line.

At most 160 characters. It follows commit-message convention just
far enough to sound professional, then confesses that extracting
the magic numbers only gave each of them a numbered alias.
"""

from pathlib import Path

# The deadpan sign-off does the work: 'clarity achieved' claims a
# victory that forty-seven numbered constants clearly did not earn.
MESSAGE = "refactor: extracted every magic number into MAGIC_NUMBER_1 through MAGIC_NUMBER_47; clarity achieved."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Print the commit message and store it as the entry."""
    print(MESSAGE)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
