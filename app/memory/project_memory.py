class ProjectMemory:

    def __init__(self):

        self.files = {}

    def add(
        self,
        path,
        content
    ):

        self.files[path] = {

            "size": len(content),

            "generated": True

        }

    def summary(self):

        return "\n".join(

            self.files.keys()

        )