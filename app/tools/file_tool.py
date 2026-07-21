from pathlib import Path


class FileTool:

    @staticmethod
    def create_file(path: str, content: str):

        file = Path(path)

        file.parent.mkdir(parents=True, exist_ok=True)

        file.write_text(content, encoding="utf-8")

        return str(file)