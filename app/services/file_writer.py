from pathlib import Path


class FileWriter:

    @staticmethod
    def save(root: str, filepath: str, content: str):

        file = Path(root) / filepath

        file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        file.write_text(
            content,
            encoding="utf-8"
        )

        return str(file)