from pathlib import Path
from typing import Iterator


def read_documents(
    file_path: Path
) -> Iterator[str]:

    with file_path.open(
        mode="r",
        encoding="utf-8"
    ) as file:

        for line in file:

            document = line.strip()

            if document:
                yield document
