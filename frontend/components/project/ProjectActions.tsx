"use client";

import {
  Download,
  Trash2,
  Play,
} from "lucide-react";

interface Props {
  project: string;
}

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

export default function ProjectActions({
  project,
}: Props) {

  async function deleteProject() {

    if (
      !confirm(
        "Delete this project?"
      )
    )
      return;

    await fetch(
      `${API}/projects/${encodeURIComponent(
        project
      )}`,
      {
        method: "DELETE",
      }
    );

    window.location.href = "/projects";
  }

  return (
    <div className="mt-8 flex flex-wrap gap-4">

      <a
        href={`${API}/projects/${encodeURIComponent(
          project
        )}/download`}
        className="rounded-xl bg-indigo-600 px-6 py-3 font-semibold hover:bg-indigo-500"
      >

        <div className="flex items-center gap-2">

          <Download size={18} />

          Download ZIP

        </div>

      </a>

      <button
        className="rounded-xl bg-green-600 px-6 py-3 font-semibold hover:bg-green-500"
      >

        <div className="flex items-center gap-2">

          <Play size={18} />

          Run Project

        </div>

      </button>

      <button
        onClick={deleteProject}
        className="rounded-xl bg-red-600 px-6 py-3 font-semibold hover:bg-red-500"
      >

        <div className="flex items-center gap-2">

          <Trash2 size={18} />

          Delete

        </div>

      </button>

    </div>
  );
}