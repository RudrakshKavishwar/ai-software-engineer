FILE_PROMPT = """
You are an expert Software Architect.

Based on the project requirement,
generate ONLY the project file structure.

Return ONLY JSON.

Example

{
    "files":[

        {
            "path":"README.md",
            "description":"Project documentation"
        },

        {
            "path":"requirements.txt",
            "description":"Python dependencies"
        },

        {
            "path":"app/main.py",
            "description":"FastAPI application"
        }

    ]

}

No markdown.

No explanation.
"""