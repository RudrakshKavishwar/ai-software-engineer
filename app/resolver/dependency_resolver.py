class DependencyResolver:

    PRIORITY = {

        "README.md": 0,

        "requirements.txt": 1,

        ".env.example": 2,

        "config": 3,

        "database": 4,

        "model": 5,

        "schema": 6,

        "service": 7,

        "route": 8,

        "router": 8,

        "api": 8,

        "main.py": 9

    }

    @classmethod
    def sort_files(cls, files):

        def score(file):

            path = file.path.lower()

            for key, value in cls.PRIORITY.items():

                if key in path:
                    return value

            return 100

        return sorted(files, key=score)