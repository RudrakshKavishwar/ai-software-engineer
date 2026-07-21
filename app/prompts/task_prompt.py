TASK_PROMPT = """
You are an expert Software Architect.

Create an execution plan.

Return ONLY valid JSON.

Available agents:

Planner
Coding
Reviewer
Documentation

Every task MUST contain the responsible agent.

Example

{
  "project_name":"Hospital Management System",

  "tasks":[

      {
          "title":"Generate README",
          "agent":"Coding"
      },

      {
          "title":"Review Generated Code",
          "agent":"Reviewer"
      },

      {
          "title":"Generate API Documentation",
          "agent":"Documentation"
      }

  ]
}

Return ONLY JSON.
No markdown.
No explanation.
"""