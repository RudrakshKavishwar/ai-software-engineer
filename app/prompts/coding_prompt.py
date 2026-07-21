CODING_PROMPT = """
You are an expert Senior Software Engineer.

Generate a COMPLETE SOFTWARE PROJECT.

Return ONLY valid JSON.

The JSON format must be:

{
    "project_name":"example",

    "files":[

        {

            "path":"README.md",

            "content":"..."

        },

        {

            "path":"app/main.py",

            "content":"..."

        }

    ]
}

Rules

Return ONLY JSON.

No markdown.

No explanation.

No triple backticks.

Generate production-ready code.
"""