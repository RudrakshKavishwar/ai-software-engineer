"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

import {
  FolderKanban,
  CalendarDays,
  ArrowRight,
  Rocket,
  FileCode2,
} from "lucide-react";

import AppShell from "@/components/ui/AppShell";

const API_URL =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

interface Project {
  name: string;
  path: string;
  created_at: string;
  status: string;
  total_files: number;
}

export default function ProjectsPage() {
  const [projects, setProjects] = useState<Project[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadProjects();
  }, []);

  async function loadProjects() {
    try {
      const res = await fetch(`${API_URL}/projects`);

      const data = await res.json();

      setProjects(
      Array.isArray(data.projects)
    ? data.projects
    : []
);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  return (
    <AppShell>
      <div className="min-h-full bg-white text-zinc-900 transition-colors duration-300 dark:bg-[#09090b] dark:text-white">

        {/* Header */}

        <div className="border-b border-zinc-200 px-10 py-10 dark:border-zinc-800">

          <div className="flex items-center gap-4">

            <div className="rounded-2xl bg-indigo-600/20 p-4">
              <FolderKanban
                size={34}
                className="text-indigo-400"
              />
            </div>

            <div>
              <h1 className="text-4xl font-bold">
                Projects
              </h1>

              <p className="mt-2 text-zinc-600 dark:text-zinc-400">
                Browse all AI generated software projects.
              </p>
            </div>

          </div>

        </div>

        <div className="mx-auto max-w-7xl px-10 py-10">

          {loading ? (

            <div className="py-20 text-center text-zinc-500">
              Loading projects...
            </div>

          ) : projects.length === 0 ? (

            <div className="rounded-3xl border border-dashed border-zinc-300 bg-white p-20 text-center shadow-sm dark:border-zinc-700 dark:bg-zinc-900">

              <Rocket
                size={60}
                className="mx-auto mb-6 text-zinc-400"
              />

              <h2 className="text-2xl font-semibold">
                No Projects Yet
              </h2>

              <p className="mt-3 text-zinc-600 dark:text-zinc-500">
                Generate your first software project.
              </p>

              <Link
                href="/generate"
                className="mt-8 inline-flex rounded-xl bg-indigo-600 px-6 py-3 font-semibold text-white shadow-lg transition-all duration-300 hover:-translate-y-1 hover:bg-indigo-500 hover:shadow-indigo-500/25"
              >
                Generate Software
              </Link>

            </div>

          ) : (

            <div className="grid gap-8 md:grid-cols-2 xl:grid-cols-3">

              {projects.map((project) => (

                <Link
                  key={project.name}
                  href={`/projects/${encodeURIComponent(project.name)}`}
                  className="group rounded-3xl border border-zinc-200 bg-white p-7 shadow-sm transition-all duration-300 hover:-translate-y-1 hover:border-indigo-500 hover:shadow-xl dark:border-zinc-800 dark:bg-zinc-900"
                >

                  <div className="mb-6 flex items-center justify-between">

                    <FolderKanban
                      size={34}
                      className="text-indigo-400"
                    />

                    <span className="rounded-full bg-green-500/10 px-3 py-1 text-xs font-semibold text-green-400">

                      {project.status}

                    </span>

                  </div>

                  <h2 className="truncate text-2xl font-bold">

                    {project.name}

                  </h2>

                  <div className="mt-4 flex items-center gap-2 text-zinc-600 dark:text-zinc-400">

                    <FileCode2 size={18} />

                    {project.total_files} files

                  </div>

                  <div className="mt-3 flex items-center gap-2 text-zinc-500 dark:text-zinc-500">

                    <CalendarDays size={16} />

                    {project.created_at}

                  </div>

                  <div className="mt-8 flex justify-end text-indigo-400">

                    <span className="flex items-center gap-2">

                      Open

                      <ArrowRight
                        size={18}
                        className="transition-transform duration-300 group-hover:translate-x-1"
                      />

                    </span>

                  </div>

                </Link>

              ))}

            </div>

          )}

        </div>

      </div>
    </AppShell>
  );
}