from pathlib import Path


def load_text(file_path):

    file = Path(file_path)

    if not file.exists():
        raise FileNotFoundError(
            "File not found"
        )

    text = file.read_text(
        encoding="utf-8"
    )

    return text