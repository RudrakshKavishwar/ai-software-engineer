"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

import AppShell from "../ui/AppShell";

import {
  FolderKanban,
  FileCode2,
  BrainCircuit,
  ScrollText,
  CalendarDays,
  ArrowRight,
  Cpu,
} from "lucide-react";

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

interface DashboardStats {
  projects: number;
  files: number;
  lines: number;
  average_files: number;
  generated_today: number;
  frameworks: Record<string, number>;
  recent_projects: {
    name: string;
    files: number;
    framework: string;
    created_at: string;
  }[];
}

export default function Dashboard() {
  const [stats, setStats] =
    useState<DashboardStats | null>(null);

  const [loading, setLoading] =
    useState(true);

  useEffect(() => {
    loadStats();
  }, []);

  async function loadStats() {
    try {
      const res = await fetch(
        `${API}/dashboard/stats`
      );

      if (!res.ok) {
        throw new Error("Failed to load dashboard.");
      }

      const data = await res.json();

      setStats(data);
      setLoading(false);
    } catch (err) {
      console.error(err);
      setLoading(false);
    }
  }

  if (loading) {
    return (
      <AppShell>
        <div className="flex h-full items-center justify-center text-zinc-500">
          Loading dashboard...
        </div>
      </AppShell>
    );
  }

  return (
    <AppShell>
      <main className="min-h-full bg-white text-zinc-900 transition-colors duration-300 dark:bg-[#09090b] dark:text-white">

        <div className="mx-auto max-w-7xl px-10 py-10">

          {/* Hero */}

          <div className="mb-12">

            <h1 className="text-5xl font-bold tracking-tight">

              BuildForge AI

            </h1>

            <p className="mt-3 text-lg text-zinc-600 dark:text-zinc-400">

              Autonomous AI Software Engineering Platform

            </p>

          </div>

          {/* Statistics */}

          <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-5">

            <StatCard
              icon={<FolderKanban />}
              title="Projects"
              value={stats?.projects ?? 0}
            />

            <StatCard
              icon={<FileCode2 />}
              title="Files"
              value={stats?.files ?? 0}
            />

            <StatCard
              icon={<ScrollText />}
              title="Lines"
              value={stats?.lines ?? 0}
            />

            <StatCard
              icon={<CalendarDays />}
              title="Today"
              value={stats?.generated_today ?? 0}
            />

            <StatCard
              icon={<BrainCircuit />}
              title="Avg Files"
              value={stats?.average_files ?? 0}
            />

          </div>

          {/* Quick Actions */}

          <div className="mt-10 flex flex-wrap gap-4">

            <Link
              href="/generate"
              className="rounded-xl bg-indigo-600 px-6 py-3 font-semibold text-white shadow-lg transition-all duration-300 hover:-translate-y-1 hover:bg-indigo-500 hover:shadow-indigo-500/25"
            >
              Generate Software
            </Link>

            <Link
              href="/projects"
              className="rounded-xl border border-zinc-300 bg-white px-6 py-3 font-semibold shadow-sm transition-all duration-300 hover:-translate-y-1 hover:border-indigo-500 hover:shadow-md dark:border-zinc-700 dark:bg-transparent"
            >
              Browse Projects
            </Link>

          </div>

          {/* Framework Distribution */}

          <div className="mt-14 rounded-3xl border border-zinc-200 bg-white p-8 shadow-sm transition-colors duration-300 dark:border-zinc-800 dark:bg-zinc-900">

            <h2 className="mb-6 flex items-center gap-3 text-2xl font-bold">

              <Cpu />

              Framework Distribution

            </h2>

            <div className="space-y-5">

              {stats &&
                Object.entries(stats.frameworks).map(
                  ([framework, count]) => (

                    <div
                      key={framework}
                    >

                      <div className="mb-2 flex justify-between">

                        <span className="capitalize">

                          {framework}

                        </span>

                        <span>

                          {count}

                        </span>

                      </div>

                      <div className="h-2 rounded-full bg-zinc-200 dark:bg-zinc-800">

                        <div
                          className="h-full rounded-full bg-indigo-500"
                          style={{
                            width: `${
                              (count /
                                Math.max(
                                  1,
                                  ...Object.values(
                                    stats.frameworks
                                  )
                                )) *
                              100
                            }%`,
                          }}
                        />

                      </div>

                    </div>

                  )
                )}

            </div>

          </div>

          {/* Recent Projects */}

          <div className="mt-14">

            <h2 className="mb-6 text-2xl font-bold">

              Recent Projects

            </h2>

            <div className="grid gap-6 md:grid-cols-2">

              {stats?.recent_projects?.length ? (
                stats.recent_projects.map((project) => (

                  <Link
                    key={project.name}
                    href={`/projects/${encodeURIComponent(project.name)}`}
                    className="group rounded-2xl border border-zinc-200 bg-white p-6 shadow-sm transition-all duration-300 hover:border-indigo-500 dark:border-zinc-800 dark:bg-zinc-900"
                  >

                    <div className="flex items-center justify-between">

                      <div>

                        <h3 className="text-xl font-semibold">

                          {project.name}

                        </h3>

                        <p className="mt-2 text-zinc-600 dark:text-zinc-400">

                          {project.framework.toUpperCase()}

                        </p>

                        <p className="mt-1 text-sm text-zinc-600 dark:text-zinc-500">

                          {project.files} Files

                        </p>

                        <p className="mt-1 text-xs text-zinc-500 dark:text-zinc-600">

                          {project.created_at}

                        </p>

                      </div>

                      <ArrowRight className="text-indigo-400 transition group-hover:translate-x-1" />

                    </div>

                  </Link>

                ))
              ) : (

                <div className="rounded-2xl border border-dashed border-zinc-300 p-10 text-center text-zinc-500 dark:border-zinc-700">

                  No projects generated yet.

                </div>

              )}

            </div>

          </div>

          {/* Platform Status */}

          <div className="mt-14 rounded-3xl border border-zinc-200 bg-white p-8 shadow-sm transition-colors duration-300 dark:border-zinc-800 dark:bg-zinc-900">

            <h2 className="mb-6 text-2xl font-bold">

              Platform Status

            </h2>

            <div className="grid gap-6 md:grid-cols-3">

              <StatusCard
                title="Backend"
                value="Running"
              />

              <StatusCard
                title="AI Engine"
                value="Ready"
              />

              <StatusCard
                title="Generator"
                value="Online"
              />

            </div>

          </div>

        </div>

      </main>
    </AppShell>
  );
}

function StatCard({
  icon,
  title,
  value,
}: {
  icon: React.ReactNode;
  title: string;
  value: string | number;
}) {
  return (
    <div className="rounded-3xl border border-zinc-200 bg-white p-6 shadow-sm transition-all duration-300 hover:-translate-y-1 hover:shadow-lg dark:border-zinc-800 dark:bg-zinc-900">

      <div className="mb-4 text-indigo-400">

        {icon}

      </div>

      <p className="text-sm text-zinc-600 dark:text-zinc-500">

        {title}

      </p>

      <h3 className="mt-2 text-4xl font-bold text-zinc-900 dark:text-white">

        {value}

      </h3>

    </div>
  );
}

function StatusCard({
  title,
  value,
}: {
  title: string;
  value: string;
}) {
  return (
    <div className="rounded-2xl border border-zinc-200 bg-zinc-50 p-6 shadow-sm dark:border-zinc-800 dark:bg-zinc-950">

      <p className="text-sm text-zinc-600 dark:text-zinc-500">

        {title}

      </p>

      <p className="mt-2 text-lg font-semibold text-green-400">

        ● {value}

      </p>

    </div>
  );
}