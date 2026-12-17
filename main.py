"""Write the sofa denial picture to the entry file.

The retriever sits like a statue in the wreckage,
chin high and eyes elsewhere, wearing the evidence
as a crown. The program only delivers the picture;
the dog delivers the denial.
Nothing in the scene is ambiguous except the dog's
account of it, which is the joke.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
# Resolve beside this file, never from the cwd.
SOURCE = os.path.join(HERE, "entry.jpg")
TARGET = "/output/entry.png"


def main() -> None:
    """Copy the picture where the gate reads it."""
    # The gate accepts a whole JPEG at this path,
    # at most 1 MiB and 1024 by 1024 pixels.
    assert 0 < os.path.getsize(SOURCE) <= 1048576
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    main()
