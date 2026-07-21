"use client";

import Link from "next/link";

import {
  FolderKanban,
  CalendarDays,
  Download,
  ArrowRight,
} from "lucide-react";

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

export interface HistoryProject {
  project: string;
  files: number;
  created_at: string;
  status: string;
}

interface Props {
  project: HistoryProject;
}

export default function HistoryCard({
  project,
}: Props) {
  return (
    <Link
      href={`/projects/${encodeURIComponent(
        project.project
      )}`}
      className="group flex items-center justify-between rounded-3xl border border-zinc-800 bg-zinc-900 p-6 transition-all duration-300 hover:border-indigo-500 hover:bg-zinc-900/90"
    >
      <div>

        <div className="flex items-center gap-3">

          <FolderKanban
            size={22}
            className="text-indigo-400"
          />

          <h2 className="text-xl font-bold">

            {project.project}

          </h2>

          <span className="rounded-full bg-green-500/20 px-3 py-1 text-xs font-semibold text-green-400">

            {project.status}

          </span>

        </div>

        <div className="mt-4 flex flex-wrap items-center gap-8 text-sm text-zinc-500">

          <div className="flex items-center gap-2">

            <CalendarDays size={15} />

            {project.created_at}

          </div>

          <div>

            {project.files} Files

          </div>

        </div>

      </div>

      <div className="flex items-center gap-3">

        <button
          onClick={(e) => {
            e.preventDefault();

            window.open(
              `${API}/projects/${encodeURIComponent(
                project.project
              )}/download`,
              "_blank"
            );
          }}
          className="rounded-xl border border-zinc-700 p-3 transition hover:border-indigo-500"
        >

          <Download size={18} />

        </button>

        <ArrowRight
          size={22}
          className="text-indigo-400 transition-transform group-hover:translate-x-1"
        />

      </div>

    </Link>
  );
}